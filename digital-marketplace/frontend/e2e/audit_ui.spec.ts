import AxeBuilder from "@axe-core/playwright";
import { expect, test, Page } from "@playwright/test";
import { createHmac } from "crypto";

// Screens added or changed by the full audit (docs/OPUS_FULL_AUDIT.md). Needs the throw-away DB of scripts/e2e_prepare.py.
const SHOTS = "../screenshots/opus-audit";
function totp(secret: string): string {
  const b32 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567"; let bits = ""; for (const c of secret) bits += b32.indexOf(c).toString(2).padStart(5, "0");
  const key = Buffer.from(bits.match(/.{8}/g)!.map((b) => parseInt(b, 2))); const ctr = Buffer.alloc(8); ctr.writeBigUInt64BE(BigInt(Math.floor(Date.now() / 30000)));
  const h = createHmac("sha1", key).update(ctr).digest(); const o = h[h.length - 1] & 15; return String(((h.readUInt32BE(o) & 0x7fffffff) % 1_000_000)).padStart(6, "0");
}
async function check(page: Page, tag: string, name: string) {
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), `overflow ${name}`).toBe(true);
  const r = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa"]).analyze();
  expect(r.violations.filter((v) => ["critical", "serious"].includes(v.impact ?? "")).map((v) => `${name}: ${v.id} ${v.nodes[0]?.html?.slice(0, 140)}`)).toEqual([]);
  await page.screenshot({ path: `${SHOTS}/${tag}-${name}.png`, fullPage: true });
}
const signUp = async (page: Page, email: string) => { await page.getByLabel("Email").fill(email); await page.getByLabel(/Password/).fill("a-strong-password-1"); await page.getByRole("button", { name: "Sign up" }).click(); };
async function admin(page: Page) {
  await page.goto("/login?next=/admin"); await page.getByLabel("Email").fill("admin@example.com"); await page.getByLabel("Password").fill("e2e-admin-password");
  await page.getByRole("button", { name: "Log in" }).click(); await page.getByLabel("One-time code").fill(totp("JBSWY3DPEHPK3PXP")); await page.getByRole("button", { name: "Log in" }).click();
  await page.waitForURL("/admin"); await expect(page.getByRole("heading", { name: "Admin control centre" })).toBeVisible();
}

test("visitor: helpful 404, copyright form, and sign-in returns to the product", async ({ page }, info) => {
  const tag = info.project.name;
  for (const u of ["/no-such-page", "/p/no-such-product"]) { const r = await page.goto(u); expect(r!.status()).toBe(404); await expect(page.getByRole("link", { name: "Browse products" })).toBeVisible(); }
  await check(page, tag, "404");
  await page.goto("/search?q=fixture"); await page.getByRole("link", { name: /E2E Fixture Ebook/ }).first().click(); await page.waitForURL(/\/p\//); const product = new URL(page.url()).pathname;
  await page.goto("/help"); const f = page.locator("#copyright");
  await f.getByLabel("Link of the product page").fill(`http://localhost:3000${product}?x=1`); await f.getByLabel("Your name").fill("Rights Owner"); await f.getByLabel("Your email").fill("owner@example.com");
  await f.getByLabel(/original work/).fill("My Book, 2020"); await f.getByLabel("What was copied").fill("Chapter two was copied."); await check(page, tag, "help-copyright");
  await f.getByRole("button", { name: "Submit complaint" }).click(); await expect(f.getByText(/complaint was received/)).toBeVisible();
  await page.goto(product); await page.getByRole("button", { name: "Add to cart" }).click(); await expect(page).toHaveURL(/\/login\?next=/);
  await page.getByRole("link", { name: /create/i }).click(); await expect(page).toHaveURL(/\/register\?next=/);
  await signUp(page, `ret-${tag}-${Date.now()}@example.com`); await page.waitForURL(`**${product}`);
  await page.getByRole("button", { name: "Add to cart" }).click(); await expect(page).toHaveURL(/cart/); await check(page, tag, "cart");
  await page.getByRole("button", { name: "Checkout" }).click(); await page.getByRole("button", { name: "Complete sandbox payment" }).click(); await expect(page).toHaveURL(/library/);
});

test("seller: identity form", async ({ page }, info) => {
  const tag = info.project.name; await page.goto("/register?next=/seller"); await signUp(page, `kyc-${tag}-${Date.now()}@example.com`); await page.waitForURL("/seller");
  await page.getByLabel(/Legal name/).fill("Form Seller LLP"); await page.getByRole("button", { name: "Register as seller" }).click(); await expect(page.getByLabel(/PAN/)).toBeVisible();
  await page.getByLabel(/PAN/).fill("12"); await page.getByRole("button", { name: "Submit KYC details" }).click(); await expect(page.getByLabel(/PAN/)).toBeVisible(); // incomplete: not sent
  await check(page, tag, "seller-kyc");
});

test("admin: ledger entries, built-in homepage wording, support and reviews, cancel does nothing", async ({ page }, info) => {
  const tag = info.project.name; await admin(page);
  await page.getByRole("tab", { name: "Ledger" }).click(); await expect(page.getByRole("region", { name: "Ledger entries" }).getByText("Payment gateway").first()).toBeVisible(); await check(page, tag, "admin-ledger");
  await page.getByRole("tab", { name: "Homepage" }).click(); await expect(page.getByLabel("en headline")).toHaveAttribute("placeholder", /Ebooks, templates/); await check(page, tag, "admin-homepage");
  await page.getByRole("tab", { name: "Support" }).click(); await expect(page.getByRole("heading", { name: "Customer reviews" })).toBeVisible(); await check(page, tag, "admin-support");
  await page.getByRole("tab", { name: "Sellers" }).click(); await expect(page.getByText(/Form Seller LLP/).first()).toBeVisible(); await check(page, tag, "admin-sellers");
  const posts: string[] = []; page.on("request", (r) => { if (r.method() !== "GET") posts.push(r.url()); }); page.on("dialog", (d) => d.dismiss());
  await page.locator("li", { hasText: "Form Seller LLP" }).first().getByRole("button", { name: "Reject" }).click(); await page.waitForTimeout(300); expect(posts).toEqual([]);
});
