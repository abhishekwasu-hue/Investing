import AxeBuilder from "@axe-core/playwright";
import { expect, test, Page } from "@playwright/test";
import { createHmac, createHash } from "crypto";
import * as fs from "fs";

// Runs against a LOCAL throw-away DB containing the REAL factory ebook set (imported as drafts; set published locally only) — see scripts/e2e_prepare.py.
const SHOTS = "../screenshots/audit";
function totp(secret: string): string {
  const b32 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567"; let bits = ""; for (const c of secret) bits += b32.indexOf(c).toString(2).padStart(5, "0");
  const key = Buffer.from(bits.match(/.{8}/g)!.map((b) => parseInt(b, 2))); const ctr = Buffer.alloc(8); ctr.writeBigUInt64BE(BigInt(Math.floor(Date.now() / 30000)));
  const h = createHmac("sha1", key).update(ctr).digest(); const o = h[h.length - 1] & 15; return String(((h.readUInt32BE(o) & 0x7fffffff) % 1_000_000)).padStart(6, "0");
}
const noHScroll = async (p: Page) => expect(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1)).toBe(true);
async function a11y(page: Page, name: string) {
  const r = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa"]).analyze();
  const bad = r.violations.filter((v) => ["critical", "serious"].includes(v.impact ?? ""));
  expect(bad.map((v) => `${name}: ${v.id} (${v.nodes.length}) ${v.nodes[0]?.html?.slice(0, 120)}`), `a11y ${name}`).toEqual([]);
}
const shot = async (p: Page, tag: string, n: string) => p.screenshot({ path: `${SHOTS}/${tag}-${n}.png`, fullPage: true });

test("customer journey on the real ebook set: discover → buy → library → authorized download", async ({ page }, info) => {
  const tag = info.project.name;
  await page.goto("/"); await expect(page.getByRole("heading", { level: 1 })).toBeVisible(); await noHScroll(page); await a11y(page, "home"); await shot(page, tag, "01-home");
  await page.goto("/category/digital-bundles"); await expect(page.getByRole("heading", { name: "Digital Bundles" })).toBeVisible();
  await expect(page.getByRole("heading", { name: /Business E-book Set/ })).toBeVisible(); await noHScroll(page); await a11y(page, "category"); await shot(page, tag, "02-category");
  await page.goto("/category/ebooks"); await expect(page.getByText(/No published products in this category yet|products?$/).first()).toBeVisible(); // individual books are drafts: not public
  await page.goto("/search?q=business"); await expect(page.getByRole("heading", { name: /Business E-book Set/ })).toBeVisible(); await a11y(page, "search"); await shot(page, tag, "03-search");
  await page.goto("/search?q=zzzznomatch"); await expect(page.getByText(/No products match/)).toBeVisible();
  await page.goto("/search?q=business"); await page.getByRole("link", { name: /Business E-book Set/ }).first().click();
  await expect(page.getByRole("heading", { level: 1 })).toContainText("Business E-book Set"); await expect(page.getByText("₹499.00").first()).toBeVisible(); await expect(page.getByText("₹2,000.00").first()).toBeVisible();
  await expect(page.getByText("75% off").first()).toBeVisible(); await expect(page.getByText(/Sharayu Gaigole/).first()).toBeVisible(); await expect(page.getByText(/USD/)).toHaveCount(0); // no invented international price
  await expect(page.getByText(/Publication Blockers/i)).toHaveCount(0); // internal workflow data stays private
  await expect(page.getByRole("heading", { name: /What.s included \(10\)/ })).toBeVisible(); await expect(page.getByRole("img", { name: /Cover of AI Marketing Playbook/ })).toBeVisible(); await expect(page.getByRole("link", { name: "Free sample (PDF)" })).toHaveCount(10);
  await noHScroll(page); await a11y(page, "product"); await shot(page, tag, "04-product");
  const email = `real-${tag}-${Date.now()}@example.com`;
  await page.getByRole("button", { name: "Add to cart" }).click(); await expect(page).toHaveURL(/login/);
  await page.goto("/register"); await page.getByLabel("Email").fill(email); await page.getByLabel(/Password/).fill("a-strong-password-1"); await page.getByRole("button", { name: "Sign up" }).click(); await page.waitForURL("/");
  await page.goto("/category/digital-bundles"); await page.getByRole("link", { name: /Business E-book Set/ }).first().click(); await page.getByRole("button", { name: "Add to cart" }).click(); await expect(page).toHaveURL(/cart/);
  await expect(page.getByText("Business E-book Set")).toBeVisible(); await a11y(page, "cart"); await shot(page, tag, "05-cart");
  await page.getByRole("button", { name: "Checkout" }).click(); await expect(page.getByText(/Sandbox mode/)).toBeVisible(); await expect(page.getByText("₹499.00")).toBeVisible(); await shot(page, tag, "06-checkout-sandbox");
  await page.getByRole("button", { name: "Simulate failed payment" }).click(); await expect(page.getByText(/no access was granted/)).toBeVisible();
  await page.goto("/library"); await expect(page.getByText(/no purchased products yet/)).toBeVisible(); // failed payment -> no entitlement
  await page.goto("/cart"); await page.getByRole("button", { name: "Checkout" }).click(); await page.getByRole("button", { name: "Complete sandbox payment" }).click(); await expect(page).toHaveURL(/library/);
  await expect(page.getByText("Business E-book Set (EB001–EB010)")).toBeVisible(); await expect(page.getByText("AI for Small Business Owners")).toBeVisible(); await expect(page.getByText("AI Implementation Guide for Indian MSMEs")).toBeVisible();
  await noHScroll(page); await a11y(page, "library"); await shot(page, tag, "07-library");
  const [dl] = await Promise.all([page.waitForEvent("download"), page.getByRole("button", { name: /EB002_V2_Premium_Ebook\.pdf/ }).click()]);
  const buf = fs.readFileSync((await dl.path())!); expect(buf.subarray(0, 5).toString()).toBe("%PDF-"); expect(buf.length).toBeGreaterThan(100000);
  const want = fs.readFileSync(process.env.FACTORY_EBOOKS_DIR + "/EB002/v2/final/RELEASE_MANIFEST.sha256", "utf8").split("\n").find((l) => l.includes("EB002_V2_Premium_Ebook.pdf"))!.split(/\s+/)[0];
  expect(createHash("sha256").update(buf).digest("hex")).toBe(want); // downloaded bytes == factory release-manifest hash
  await page.goto("/account"); await expect(page.getByRole("heading", { name: "My account" })).toBeVisible(); await a11y(page, "account"); await shot(page, tag, "08-account");
  await page.getByRole("link", { name: /AMW-/ }).first().click(); await expect(page.getByRole("heading", { name: /Order AMW-/ })).toBeVisible(); await expect(page.getByText(/not a tax invoice/)).toBeVisible();
  await expect(page.getByText("₹499.00").first()).toBeVisible(); await noHScroll(page); await a11y(page, "order"); await shot(page, tag, "09-order-confirmation");
});

test("staff dashboards: seller and admin with the real set (drafts visible, publication gate shown)", async ({ page }, info) => {
  const tag = info.project.name;
  await page.goto("/login"); await page.getByLabel("Email").fill("admin@example.com"); await page.getByLabel("Password").fill("e2e-admin-password");
  await page.getByRole("button", { name: "Log in" }).click(); await page.getByLabel("One-time code").fill(totp("JBSWY3DPEHPK3PXP")); await page.getByRole("button", { name: "Log in" }).click(); await page.waitForURL("/");
  await page.goto("/admin"); await expect(page.getByRole("heading", { name: "Admin control centre" })).toBeVisible(); await a11y(page, "admin-overview"); await shot(page, tag, "10-admin-overview");
  await page.getByRole("tab", { name: "Products", exact: true }).click(); await expect(page.getByText("AI Marketing Playbook")).toBeVisible(); await a11y(page, "admin-products"); await shot(page, tag, "11-admin-products");
  await page.getByRole("tab", { name: "Orders" }).click(); await a11y(page, "admin-orders"); await shot(page, tag, "12-admin-orders");
  await page.getByRole("tab", { name: "Ledger" }).click(); await expect(page.getByText(/Ledger balanced/)).toBeVisible(); await shot(page, tag, "13-admin-ledger");
  await page.goto("/seller"); await expect(page.getByRole("heading", { name: /Sell on AMW|Seller dashboard/ })).toBeVisible(); await a11y(page, "seller"); await shot(page, tag, "14-seller");
});

test("admin support, coupons, system; customer help ticket reaches the admin queue", async ({ page, browser }, info) => {
  const tag = info.project.name, subject = `Audit ticket ${tag} ${Date.now()}`;
  const guestCtx = await browser.newContext(info.project.use as any); const guest = await guestCtx.newPage(); await guest.goto("/help");
  await guest.getByLabel("Email", { exact: true }).fill("customer@example.com"); await guest.getByLabel("Subject").fill(subject); await guest.getByLabel("Message").fill("I cannot find my download."); await guest.getByRole("button", { name: "Send" }).click();
  await expect(guest.getByText(/we received your message/)).toBeVisible(); await a11y(guest, "help"); await shot(guest, tag, "15-help"); await guestCtx.close();
  await page.goto("/login"); await page.getByLabel("Email").fill("admin@example.com"); await page.getByLabel("Password").fill("e2e-admin-password");
  await page.getByRole("button", { name: "Log in" }).click(); await page.getByLabel("One-time code").fill(totp("JBSWY3DPEHPK3PXP")); await page.getByRole("button", { name: "Log in" }).click(); await page.waitForURL("/");
  await page.goto("/admin"); await page.getByRole("tab", { name: "Support" }).click(); await expect(page.getByText(subject)).toBeVisible(); await a11y(page, "admin-support"); await shot(page, tag, "16-admin-support");
  const li = page.locator("li", { hasText: subject }); await li.getByRole("button", { name: "Mark resolved" }).click(); await expect(page.locator("li", { hasText: subject }).getByText(/resolved/)).toBeVisible();
  await page.getByRole("tab", { name: "Coupons" }).click(); const code = `LAUNCH${Date.now() % 100000}`;
  await page.getByLabel("Coupon code").fill(code); await page.getByLabel("Coupon value").fill("10"); await page.getByRole("button", { name: "Create coupon" }).click(); await expect(page.getByText(code)).toBeVisible(); await a11y(page, "admin-coupons"); await shot(page, tag, "17-admin-coupons");
  await page.getByRole("tab", { name: "System" }).click(); await expect(page.getByText("Stored files")).toBeVisible(); await expect(page.getByText(/unscanned/i).first()).toBeVisible(); await a11y(page, "admin-system"); await shot(page, tag, "18-admin-system");
});

async function adminLogin(page: Page) {
  await page.goto("/login"); await page.locator("input[type=email]").fill("admin@example.com"); await page.locator("input[type=password]").fill("e2e-admin-password");
  await page.locator("form button.btn").click(); await page.getByLabel("One-time code").fill(totp("JBSWY3DPEHPK3PXP")); await page.locator("form button.btn").click(); await page.waitForURL("/");
}

test("admin business configuration, price editor, governance and scanner/quarantine panels", async ({ page }, info) => {
  const tag = info.project.name;
  await adminLogin(page); await page.goto("/admin");
  await page.getByRole("tab", { name: "Business" }).click(); await expect(page.getByText("download.max_per_file")).toBeVisible();
  await expect(page.getByText(/Locked: Not available/).first()).toBeVisible();       // unapproved features are visibly locked
  const box = page.getByLabel("download.max_per_file"); await box.fill("7"); await box.locator("xpath=following-sibling::button").click();
  await expect(page.getByText("Saved download.max_per_file")).toBeVisible();
  await box.fill("5"); await box.locator("xpath=following-sibling::button").click();  // restore default
  await a11y(page, "admin-business"); await shot(page, tag, "19-admin-business");
  await page.getByRole("tab", { name: "Products", exact: true }).click();
  const bundle = page.locator("li", { hasText: "Business E-book Set" }).first();
  await expect(bundle.getByText(/bundle/)).toBeVisible(); await bundle.getByRole("button", { name: "Prices" }).click();
  await expect(bundle.getByText(/locked \(owner-approved\).*₹499\.00.*₹2,000\.00/)).toBeVisible(); // set price is protected
  const book = page.locator("li", { hasText: "AI Marketing Playbook" }).first();
  await expect(book.getByText(/Publication blocked by \d+ item/)).toBeVisible(); await expect(book.getByText("factory EB004")).toBeVisible();
  const fixture = page.locator("li", { hasText: "E2E Fixture Ebook" }).first(); await fixture.getByRole("button", { name: "Prices" }).click();
  await expect(fixture.getByLabel("Price").first()).toHaveValue("499"); await a11y(page, "admin-products-governance"); await shot(page, tag, "20-admin-products-governance");
  await page.getByRole("tab", { name: "System" }).click(); await expect(page.getByText("Malware scanner")).toBeVisible(); await expect(page.getByText(/No scanner configured/)).toBeVisible();
  await expect(page.getByText(/Quarantine and scan review/)).toBeVisible(); await a11y(page, "admin-system-quarantine"); await shot(page, tag, "21-admin-system-quarantine");
});

test("storefront: price filter, top-rated sort, verify-email page, library help", async ({ page }, info) => {
  const tag = info.project.name;
  await page.goto("/search"); await page.getByLabel("Sort").selectOption("rating"); await expect(page).toHaveURL(/sort=rating/);
  await page.getByLabel("Min price").fill("100"); await page.getByLabel("Max price").fill("600"); await page.getByRole("button", { name: "Apply" }).click(); await expect(page).toHaveURL(/min_price=10000.*max_price=60000|max_price=60000.*min_price=10000/);
  await expect(page.getByRole("heading", { name: /Business E-book Set/ })).toBeVisible(); await a11y(page, "search-filters"); await shot(page, tag, "22-search-price-rating");
  await page.getByLabel("Min price").fill("1000"); await page.getByRole("button", { name: "Apply" }).click(); await expect(page.getByText(/No products match/)).toBeVisible(); // price filter really filters
  await page.goto("/verify-email?token=garbage"); await expect(page.locator("p[role=alert]")).toContainText("invalid or has expired"); await a11y(page, "verify-email");
  await page.goto("/p/e2e-fixture-ebook-test-data"); await expect(page.getByText(/Refund policy|Instant, secure download/).first()).toBeVisible();
});
