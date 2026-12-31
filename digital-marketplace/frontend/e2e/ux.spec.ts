import AxeBuilder from "@axe-core/playwright";
import { expect, test, Page } from "@playwright/test";
import { createHmac } from "crypto";
import { answer, openTab } from "./helpers";

// What the UX audit promised (docs/UX_AUDIT.md). Needs the throw-away DB of scripts/e2e_prepare.py.
function totp(secret: string): string {
  const b32 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567"; let bits = ""; for (const c of secret) bits += b32.indexOf(c).toString(2).padStart(5, "0");
  const key = Buffer.from(bits.match(/.{8}/g)!.map((b) => parseInt(b, 2))); const ctr = Buffer.alloc(8); ctr.writeBigUInt64BE(BigInt(Math.floor(Date.now() / 30000)));
  const h = createHmac("sha1", key).update(ctr).digest(); const o = h[h.length - 1] & 15; return String(((h.readUInt32BE(o) & 0x7fffffff) % 1_000_000)).padStart(6, "0");
}
async function clean(page: Page, name: string) {
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), `overflow ${name}`).toBe(true);
  const r = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa"]).analyze();
  expect(r.violations.filter((v) => ["critical", "serious"].includes(v.impact ?? "")).map((v) => `${name}: ${v.id} ${v.nodes[0]?.html?.slice(0, 140)}`)).toEqual([]);
}
async function admin(page: Page) {
  await page.goto("/login?next=/admin"); await page.getByLabel("Email").fill("admin@example.com"); await page.getByLabel("Password").fill("e2e-admin-password");
  await page.getByRole("button", { name: "Log in" }).click(); await page.getByLabel("One-time code").fill(totp("JBSWY3DPEHPK3PXP")); await page.getByRole("button", { name: "Log in" }).click();
  await page.waitForURL("**/admin"); await expect(page.getByRole("heading", { name: "Admin control centre" })).toBeVisible();
}
const FIXTURE = "/p/e2e-fixture-ebook-test-data";

test("header, menu and filters leave room for the content", async ({ page }) => {
  await page.goto("/search"); await expect(page.getByRole("heading", { name: /E2E Fixture Ebook/ })).toBeVisible();
  expect(await page.evaluate(() => document.querySelector("header")!.offsetHeight)).toBeLessThanOrEqual(125);
  if ((page.viewportSize()?.width ?? 0) < 768) {
    await expect(page.getByLabel("Min price")).toBeHidden(); // results first; filters on request
    await page.getByRole("button", { name: "Filters" }).click(); await expect(page.getByLabel("Min price")).toBeVisible();
    await page.getByRole("button", { name: "Menu" }).click(); await clean(page, "menu"); await page.getByRole("navigation", { name: "Menu" }).getByRole("link", { name: "Log in" }).click(); await expect(page).toHaveURL(/\/login/);
    await expect(page.getByRole("navigation", { name: "Menu" })).toHaveCount(0); // the menu closes after a choice
  }
  await page.goto("/search?fmt=epub&max_price=100"); await expect(page.getByText(/No products match/)).toBeVisible();
  await page.getByRole("button", { name: "Clear filters" }).last().click(); await expect(page.getByRole("heading", { name: /E2E Fixture Ebook/ })).toBeVisible(); // never a dead end
});

test("buying: cart count, coupon preview equals the charge, success message, owned state, review form for buyers", async ({ page, request }, info) => {
  const code = `UX${info.project.name.slice(0, 1).toUpperCase()}${Date.now() % 1e7}`;
  const { access_token } = await (await request.post("/api/auth/login", { data: { email: "admin@example.com", password: "e2e-admin-password", otp: totp("JBSWY3DPEHPK3PXP") } })).json();
  expect((await request.post("/api/admin/coupons", { headers: { Authorization: `Bearer ${access_token}` }, data: { code, kind: "percent", value: 1000 } })).ok()).toBeTruthy();
  await page.goto(`/register?next=${FIXTURE}`); await page.getByLabel("Email").fill(`ux-${info.project.name}-${Date.now()}@example.com`);
  const pw = page.getByLabel("Password"); await pw.fill("a-strong-password-1"); await page.getByRole("button", { name: "Show" }).click(); await expect(pw).toHaveAttribute("type", "text");
  await page.getByRole("button", { name: "Sign up" }).click(); await page.waitForURL(`**${FIXTURE}`);
  await page.getByRole("button", { name: "Add to cart" }).click(); await expect(page).toHaveURL(/cart/); await expect(page.getByRole("link", { name: "Cart (1)" })).toBeVisible();
  await page.getByLabel("Coupon code").fill("NOPE"); await page.getByRole("button", { name: "Apply" }).click(); await expect(page.getByText("Coupon is not valid")).toBeVisible();
  await page.getByLabel("Coupon code").fill(code); await page.getByRole("button", { name: "Apply" }).click(); await expect(page.getByText("−₹49.90")).toBeVisible(); await expect(page.getByText("₹449.10")).toBeVisible(); await clean(page, "cart");
  await page.getByRole("button", { name: "Checkout" }).click(); await expect(page.getByText(/Sandbox mode/)).toBeVisible(); await expect(page.getByText("₹449.10")).toBeVisible(); await clean(page, "pay");
  await page.getByRole("button", { name: "Complete sandbox payment" }).click(); await expect(page.getByText(/Payment successful/)).toBeVisible(); await expect(page.getByRole("link", { name: "Cart", exact: true })).toBeVisible(); await clean(page, "library");
  await page.goto("/library?paid=AMW-FAKE"); await expect(page.getByText("fixture.pdf")).toBeVisible(); await expect(page.getByText(/Payment successful/)).toHaveCount(0); // the address alone claims nothing
  await page.goto(FIXTURE); await expect(page.getByText("Already in your library")).toBeVisible(); await expect(page.getByRole("button", { name: "Add to cart" })).toHaveCount(0);
  await page.getByLabel("Your review").fill("Clear and useful."); await page.getByRole("button", { name: "Submit review" }).click(); await expect(page.getByText("Thanks for your review.")).toBeVisible(); await clean(page, "product-owned");
  const H = { Authorization: `Bearer ${access_token}` }; // leave the shared test product without ratings (the SEO test checks that none are invented)
  for (const r of await (await request.get("/api/admin/reviews", { headers: H })).json()) if (r.body === "Clear and useful." && r.status === "visible") expect((await request.post(`/api/admin/reviews/${r.id}/status`, { headers: H, data: { status: "hidden", reason: "automated test clean-up" } })).ok()).toBeTruthy();
  await page.goto("/account"); await page.getByRole("link", { name: /AMW-/ }).first().click(); await page.getByRole("link", { name: /Need help with this order/ }).click(); await expect(page.getByLabel(/Order number/)).toHaveValue(/^AMW-/);
});

test("every storefront page works in every language without overflow or missing words", async ({ page }) => {
  for (const lang of ["mr", "hi", "de", "ar", "ja"]) {
    await page.context().addCookies([{ name: "amw_lang", value: lang, url: new URL(page.url() === "about:blank" ? "http://localhost:3000" : page.url()).origin }]);
    for (const u of ["/", "/search", FIXTURE, "/login", "/register", "/forgot", "/help"]) { await page.goto(u); await expect(page.locator("html")).toHaveAttribute("lang", lang);
      expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), `${lang} ${u}`).toBe(true);
      expect(await page.locator("main").innerText(), `${lang} ${u}`).not.toMatch(/undefined|\{[nx]\}|\bLicence\b|Forgot password|Reviews\b/); }
  }
});

test("admin: section survives reload and back, refund asks first, settings in everyday units", async ({ page }, info) => {
  await admin(page); await expect(page.getByRole("heading", { name: "Needs attention" })).toBeVisible(); await clean(page, "overview");
  await openTab(page, "Orders"); await page.reload(); await expect(page.getByLabel("Find an order")).toBeVisible(); await clean(page, "orders");
  const posts: string[] = []; page.on("request", (r) => { if (r.method() !== "GET") posts.push(r.url()); });
  const refund = page.getByRole("button", { name: "Refund", exact: true });
  if (await refund.count()) { await refund.first().click(); await expect(page.getByRole("dialog").getByRole("heading", { name: /Refund ₹/ })).toBeVisible(); await clean(page, "refund-dialog"); await answer(page, "Cancel"); await refund.first().click(); await page.keyboard.press("Escape"); await expect(page.getByRole("dialog")).toHaveCount(0); expect(posts).toEqual([]); }
  await openTab(page, "Business"); await expect(page.getByLabel("Download link lifetime")).toHaveValue("5"); await expect(page.getByLabel("Currencies accepted")).toHaveValue("INR, USD"); await clean(page, "business");
  await page.goBack(); await expect(page.getByLabel("Find an order")).toBeVisible();
  await openTab(page, "Audit"); await page.getByLabel("Find an entry").fill("admin@example.com"); await expect(page.getByText("Auth: login").first()).toBeVisible(); await clean(page, "audit");
  await openTab(page, "Products"); await page.getByLabel("Find a product").fill("EB004"); await expect(page.getByText("AI Marketing Playbook")).toBeVisible(); await expect(page.getByText("AI for Small Business Owners")).toHaveCount(0);
  if (info.project.name === "mobile") await expect(page.getByLabel("Section", { exact: true })).toBeVisible();
});

test("admin: a slow answer from the section just left never blocks the open one", async ({ page }) => {
  await admin(page);
  let late = 0; await page.route("**/api/admin/overview", async (r) => { await new Promise((f) => setTimeout(f, 1500)); await r.continue(); late++; });
  await page.goto("/admin"); await openTab(page, "Homepage"); await expect(page.getByLabel("en headline")).toBeVisible();
  await expect.poll(() => late).toBeGreaterThan(1); await page.waitForTimeout(400); await expect(page.getByLabel("en headline")).toBeVisible();
});
