import { expect, test } from "@playwright/test";
import { answer, openTab } from "./helpers";
import { createHmac } from "crypto";

const SHOTS = "../screenshots";
function totp(secret: string): string {
  const b32 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567"; let bits = ""; for (const c of secret) bits += b32.indexOf(c).toString(2).padStart(5, "0");
  const key = Buffer.from(bits.match(/.{8}/g)!.map((b) => parseInt(b, 2)));
  const ctr = Buffer.alloc(8); ctr.writeBigUInt64BE(BigInt(Math.floor(Date.now() / 30000)));
  const h = createHmac("sha1", key).update(ctr).digest(); const o = h[h.length - 1] & 15;
  return String(((h.readUInt32BE(o) & 0x7fffffff) % 1_000_000)).padStart(6, "0");
}
const noHScroll = async (page: any) => expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1)).toBe(true);

test("customer: discover → buy (sandbox) → authorized download", async ({ page }, info) => {
  const tag = info.project.name;
  await page.goto("/"); await expect(page.getByRole("heading", { name: /Ebooks, templates/ })).toBeVisible();
  await noHScroll(page); await page.screenshot({ path: `${SHOTS}/${tag}-home.png`, fullPage: true });
  await page.getByRole("searchbox", { name: "Search products" }).fill("fixture"); await page.keyboard.press("Enter");
  await expect(page.getByRole("heading", { name: /E2E Fixture Ebook/ })).toBeVisible(); await noHScroll(page);
  await page.screenshot({ path: `${SHOTS}/${tag}-search.png` });
  await page.getByRole("link", { name: /E2E Fixture Ebook/ }).first().click();
  await expect(page.getByRole("heading", { level: 1 })).toContainText("E2E Fixture Ebook"); await expect(page.getByText("₹499.00").first()).toBeVisible(); await noHScroll(page);
  await page.screenshot({ path: `${SHOTS}/${tag}-product.png`, fullPage: true });
  // unauthenticated: protected area redirects to login
  await page.getByRole("button", { name: "Add to cart" }).click(); await expect(page).toHaveURL(/login/);
  const email = `buyer-${tag}-${Date.now()}@example.com`;
  await page.goto("/register"); await page.getByLabel("Email").fill(email); await page.getByLabel(/Password/).fill("a-strong-password-1"); await page.getByRole("button", { name: "Sign up" }).click();
  await page.waitForURL("/"); await page.goto("/search?q=fixture"); await page.getByRole("link", { name: /E2E Fixture Ebook/ }).first().click();
  await page.getByRole("button", { name: "Add to cart" }).click(); await expect(page).toHaveURL(/cart/);
  await expect(page.getByText("E2E Fixture Ebook (test data)")).toBeVisible(); await page.screenshot({ path: `${SHOTS}/${tag}-cart.png` });
  await page.getByRole("button", { name: "Checkout" }).click(); await expect(page.getByText(/Sandbox mode/)).toBeVisible(); await noHScroll(page);
  await page.screenshot({ path: `${SHOTS}/${tag}-checkout-sandbox.png` });
  await page.getByRole("button", { name: "Complete sandbox payment" }).click(); await expect(page).toHaveURL(/library/);
  await expect(page.getByText("fixture.pdf")).toBeVisible(); await noHScroll(page); await page.screenshot({ path: `${SHOTS}/${tag}-library.png` });
  const [dl] = await Promise.all([page.waitForEvent("download"), page.getByRole("button", { name: /fixture.pdf/ }).click()]);
  expect(dl.suggestedFilename()).toBe("fixture.pdf");
  const path = await dl.path(); const fs = await import("fs"); expect(fs.readFileSync(path!).subarray(0, 5).toString()).toBe("%PDF-");
});

test("admin: MFA login and control centre", async ({ page }, info) => {
  const tag = info.project.name;
  await page.goto("/login"); await page.getByLabel("Email").fill("admin@example.com"); await page.getByLabel("Password").fill("e2e-admin-password");
  await page.getByRole("button", { name: "Log in" }).click(); await expect(page.getByLabel("One-time code")).toBeVisible();
  await page.getByLabel("One-time code").fill(totp("JBSWY3DPEHPK3PXP")); await page.getByRole("button", { name: "Log in" }).click(); await page.waitForURL("/");
  await page.goto("/admin"); await expect(page.getByRole("heading", { name: "Admin control centre" })).toBeVisible(); await expect(page.getByText("Customers")).toBeVisible();
  await noHScroll(page); await page.screenshot({ path: `${SHOTS}/${tag}-admin-overview.png`, fullPage: true });
  await openTab(page, "Ledger"); await expect(page.getByText(/Ledger balanced/)).toBeVisible();
  await openTab(page, "Commission"); await expect(page.getByText(/inactive until approved/).first()).toBeVisible();
});

test("seller: register → KYC → shop → draft product (admin verifies via API)", async ({ page, request }, info) => {
  const tag = info.project.name, email = `seller-${tag}-${Date.now()}@example.com`;
  await page.goto("/register"); await page.getByLabel("Email").fill(email); await page.getByLabel(/Password/).fill("a-strong-password-1"); await page.getByRole("button", { name: "Sign up" }).click(); await page.waitForURL("/");
  await page.goto("/seller"); await page.getByLabel(/Legal name/).fill("E2E Seller LLP"); await page.getByRole("button", { name: "Register as seller" }).click();
  await expect(page.getByText("Seller dashboard")).toBeVisible(); await expect(page.getByText(/awaiting admin verification/)).toBeVisible();
  await page.getByLabel(/PAN/).fill("1234"); await page.getByLabel("Business address").fill("1 Test Street"); await page.getByRole("button", { name: "Submit KYC details" }).click(); await expect(page.getByText("Waiting for check")).toBeVisible();
  await page.getByLabel("Shop name").fill(`E2E Shop ${tag}`); await page.getByRole("button", { name: "Create shop" }).click(); await expect(page.getByText(`E2E Shop ${tag}`)).toBeVisible();
  // staff verifies the seller through the real admin API (MFA login)
  const login = await request.post("/api/auth/login", { data: { email: "admin@example.com", password: "e2e-admin-password", otp: totp("JBSWY3DPEHPK3PXP") } });
  const { access_token } = await login.json(); const ah = { Authorization: `Bearer ${access_token}` };
  const sellers = await (await request.get("/api/admin/sellers", { headers: ah })).json();
  const mine = sellers.find((s: any) => s.legal_name === "E2E Seller LLP" && s.kyc_status === "submitted");
  expect((await request.post(`/api/admin/sellers/${mine.id}/decision`, { headers: ah, data: { decision: "approve" } })).ok()).toBeTruthy();
  await page.reload(); await expect(page.getByRole("heading", { name: "New product" })).toBeVisible(); await noHScroll(page);
  await page.getByLabel("Title").fill("Seller Draft Planner"); await page.getByLabel("Category").selectOption({ label: "Digital Planners" }); await page.getByLabel("Price INR").fill("299");
  await page.getByRole("button", { name: "Create draft" }).click(); await expect(page.getByText("Seller Draft Planner")).toBeVisible();
  await page.screenshot({ path: `${SHOTS}/${tag}-seller-dashboard.png`, fullPage: true });
});

test("admin: category management UI", async ({ page }, info) => {
  const tag = info.project.name, stamp = Date.now(), slug = `e2e-${tag}-${stamp}`, cname = `E2E Cat ${tag} ${stamp}`;
  await page.goto("/login"); await page.getByLabel("Email").fill("admin@example.com"); await page.getByLabel("Password").fill("e2e-admin-password");
  await page.getByRole("button", { name: "Log in" }).click(); await page.getByLabel("One-time code").fill(totp("JBSWY3DPEHPK3PXP")); await page.getByRole("button", { name: "Log in" }).click(); await page.waitForURL("/");
  await page.goto("/admin"); await openTab(page, "Categories");
  await page.getByLabel("Slug").fill(slug); await page.getByLabel("English name").fill(cname); await page.getByLabel("Formats").fill("pdf, zip"); await page.getByRole("button", { name: "Add category" }).click();
  await expect(page.locator("li", { hasText: cname })).toBeVisible(); await noHScroll(page); await page.screenshot({ path: `${SHOTS}/${tag}-admin-categories.png` });
  await page.goto("/search"); await expect(page.getByLabel("Category").locator("option", { hasText: cname })).toHaveCount(1); // available to shoppers with no code change
  await page.goto(`/category/${slug}`); await expect(page.getByRole("heading", { name: cname })).toBeVisible(); await expect(page.getByText("No products here yet.")).toBeVisible();
  await page.goto("/"); await expect(page.getByRole("link", { name: cname })).toHaveCount(0); // the homepage lists only categories that have something to sell
});

test("i18n: Marathi UI switch persists, product content untouched, no overflow", async ({ page }, info) => {
  const tag = info.project.name;
  await page.goto("/");
  await page.getByLabel("Language").selectOption("mr");
  await expect(page.getByRole("heading", { name: /ई-पुस्तके, टेम्पलेट आणि टूल्स/ })).toBeVisible();
  await expect(page.locator("html")).toHaveAttribute("lang", "mr");
  await noHScroll(page); await page.screenshot({ path: `${SHOTS}/${tag}-home-marathi.png`, fullPage: true });
  await page.goto("/search?q=fixture");
  await expect(page.getByRole("heading", { name: /E2E Fixture Ebook/ })).toBeVisible(); // product text is content, not UI
  await expect(page.getByText("क्रम")).toBeVisible(); await noHScroll(page);
  await page.getByLabel("Language").selectOption("en"); await expect(page.locator("html")).toHaveAttribute("lang", "en");
});

test("admin: homepage CMS edits the storefront hero without code changes", async ({ page }, info) => {
  const tag = info.project.name, headline = `Headline ${tag} ${Date.now()}`;
  await page.goto("/login"); await page.getByLabel("Email").fill("admin@example.com"); await page.getByLabel("Password").fill("e2e-admin-password");
  await page.getByRole("button", { name: "Log in" }).click(); await page.getByLabel("One-time code").fill(totp("JBSWY3DPEHPK3PXP")); await page.getByRole("button", { name: "Log in" }).click(); await page.waitForURL("/");
  await page.goto("/admin"); await openTab(page, "Homepage");
  await page.getByLabel("en headline").fill(headline); await page.getByRole("button", { name: "Save homepage" }).click(); await expect(page.getByText("Homepage saved")).toBeVisible();
  await page.goto("/");  // the public homepage data is cached for up to 10 s (performance) -> poll
  await expect.poll(async () => { await page.reload(); return (await page.getByRole("heading", { level: 1 }).innerText()); }, { timeout: 25000, intervals: [1500] }).toBe(headline); await noHScroll(page);
  await page.goto("/admin"); await openTab(page, "Homepage"); await page.getByLabel("en headline").fill(""); await page.getByRole("button", { name: "Save homepage" }).click(); // restore defaults
  await expect(page.getByText("Homepage saved")).toBeVisible();
  await page.goto("/"); await expect.poll(async () => { await page.reload(); return (await page.getByRole("heading", { level: 1 }).innerText()); }, { timeout: 25000, intervals: [1500] }).toMatch(/Ebooks, templates/); // leave the shared homepage as it was
});

test("admin: create product in UI → upload → review → publish → visible", async ({ page }, info) => {
  const tag = info.project.name, title = `UI Created ${tag} ${Date.now()}`;
  const pdf = Buffer.from("%PDF-1.4\n" + "x".repeat(200));
  await page.goto("/login"); await page.getByLabel("Email").fill("admin@example.com"); await page.getByLabel("Password").fill("e2e-admin-password");
  await page.getByRole("button", { name: "Log in" }).click(); await page.getByLabel("One-time code").fill(totp("JBSWY3DPEHPK3PXP")); await page.getByRole("button", { name: "Log in" }).click(); await page.waitForURL("/");
  await page.goto("/admin"); await openTab(page, "Products");
  await page.getByText("New first-party product (draft)").click(); await page.getByLabel("Product title").fill(title); await page.getByLabel("Product category").selectOption({ label: "E-books" });
  await page.getByLabel("Price INR").fill("99"); await page.getByLabel("Description").fill("Created through the admin UI for an automated test. ".repeat(3));
  await page.getByLabel("Product file").setInputFiles({ name: "ui.pdf", mimeType: "application/pdf", buffer: pdf });
  await page.getByRole("button", { name: "Create draft" }).click(); await expect(page.getByText(/Draft created/)).toBeVisible();
  await expect(page.getByText(title)).toBeVisible(); await noHScroll(page);
  await page.goto("/search?q=" + encodeURIComponent(title.split(" ").slice(0, 3).join(" "))); await expect(page.getByText(title)).toHaveCount(0); // drafts are not public
  await page.goto("/admin"); await openTab(page, "Moderation");
  const row = page.locator("li", { hasText: title }); await row.getByRole("button", { name: "Submit for review" }).click();
  await row.getByRole("button", { name: "Approve" }).click(); await row.getByRole("button", { name: "Publish" }).click(); await answer(page, "Publish now");
  await expect(page.locator("li", { hasText: title })).toHaveCount(0); // leaves the queue once published
  await page.goto("/search?q=" + encodeURIComponent(title.split(" ").slice(0, 3).join(" "))); await expect(page.getByRole("heading", { name: title })).toBeVisible();
  await page.screenshot({ path: `${SHOTS}/${tag}-admin-created-product-live.png` });
});

test("customer: wishlist and verified-purchase review gate in the UI", async ({ page }, info) => {
  const tag = info.project.name, email = `rev-${tag}-${Date.now()}@example.com`;
  await page.goto("/register"); await page.getByLabel("Email").fill(email); await page.getByLabel(/Password/).fill("a-strong-password-1"); await page.getByRole("button", { name: "Sign up" }).click(); await page.waitForURL("/");
  await page.goto("/search?q=fixture"); await page.getByRole("link", { name: /E2E Fixture Ebook/ }).first().click();
  await page.getByRole("button", { name: "Add to wishlist" }).click(); await expect(page.getByText("Saved to wishlist")).toBeVisible();
  await expect(page.getByText(/Only customers who bought/)).toBeVisible(); await expect(page.getByRole("button", { name: "Submit review" })).toHaveCount(0); // not purchased -> no form (the server refuses it too: backend tests)
  await page.goto("/wishlist"); await expect(page.getByRole("heading", { name: /E2E Fixture Ebook/ })).toBeVisible(); await noHScroll(page);
  await page.getByRole("button", { name: "Remove" }).click(); await expect(page.getByText(/Nothing saved yet/)).toBeVisible();
});

test("SEO: robots, sitemap (published only), product JSON-LD escaped", async ({ page, request }) => {
  const robots = await (await request.get("/robots.txt")).text();
  expect(robots).toContain("Disallow: /admin"); expect(robots).toContain("sitemap.xml");
  const sm = await (await request.get("/sitemap.xml")).text();
  expect(sm).toContain("/p/e2e-fixture-ebook-test-data"); expect(sm).not.toContain("/admin");
  await page.goto("/p/e2e-fixture-ebook-test-data");
  const ld = JSON.parse(await page.locator('script[type="application/ld+json"]').innerText());
  expect(ld["@type"]).toBe("Product"); expect(ld.offers.priceCurrency).toBe("INR"); expect(ld.aggregateRating).toBeUndefined(); // no fabricated ratings
  await expect(page.locator("link[rel=canonical]")).toHaveAttribute("href", /\/p\/e2e-fixture-ebook-test-data$/);
});

test("dashboards are English-only even when the storefront language is Marathi", async ({ page }) => {
  await page.goto("/"); await page.getByLabel("Language").selectOption("mr"); await expect(page.locator("html")).toHaveAttribute("lang", "mr");
  await page.goto("/login"); await page.locator("input[type=email]").fill("admin@example.com"); await page.locator("input[type=password]").fill("e2e-admin-password");
  await page.locator("form button.btn").click(); await page.locator("input[autocomplete=one-time-code]").fill(totp("JBSWY3DPEHPK3PXP")); await page.locator("form button.btn").click(); await page.waitForURL("/");
  await page.goto("/admin");
  await expect(page.getByRole("heading", { name: "Admin control centre" })).toBeVisible();
  await expect(page.locator("html")).toHaveAttribute("lang", "en");
  await expect(page.getByLabel("Language")).toHaveCount(0);                       // no language switcher on dashboards
  const menu = page.getByRole("button", { name: "Menu" }); if (await menu.isVisible()) await menu.click();
  await expect(page.getByRole("link", { name: "Browse" })).toBeVisible();          // header/footer in English
  await expect(page.getByRole("link", { name: "Terms of service" })).toBeVisible();
  await page.goto("/seller"); await expect(page.locator("html")).toHaveAttribute("lang", "en"); await expect(page.getByLabel("Language")).toHaveCount(0);
  await page.goto("/"); await expect(page.locator("html")).toHaveAttribute("lang", "mr"); // storefront keeps the visitor's choice
  await page.getByLabel("Language").selectOption("en");
});

test("global languages: Arabic is RTL, Japanese/German render, no overflow, product content unchanged", async ({ page }) => {
  await page.goto("/");
  await page.getByLabel("Language", { exact: true }).selectOption("ar");
  await expect(page.locator("html")).toHaveAttribute("lang", "ar"); await expect(page.locator("html")).toHaveAttribute("dir", "rtl");
  await expect(page.getByRole("heading", { level: 1 })).toContainText("كتب إلكترونية"); await noHScroll(page);
  await page.screenshot({ path: `${SHOTS}/${test.info().project.name}-home-arabic-rtl.png`, fullPage: true });
  await page.getByLabel("Language", { exact: true }).selectOption("de"); await expect(page.locator("html")).toHaveAttribute("dir", "ltr");
  await expect(page.getByRole("heading", { level: 1 })).toContainText("E-Books, Vorlagen"); await noHScroll(page);
  await page.goto("/search?q=fixture"); await expect(page.getByRole("heading", { name: /E2E Fixture Ebook/ })).toBeVisible(); await noHScroll(page);
  await page.getByLabel("Language", { exact: true }).selectOption("ja"); await expect(page.getByRole("heading", { level: 1 })).toContainText("検索結果"); await noHScroll(page);
  await page.getByLabel("Language", { exact: true }).selectOption("en");
});
