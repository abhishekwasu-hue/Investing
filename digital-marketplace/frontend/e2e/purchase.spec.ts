import { expect, test } from "@playwright/test";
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
  await page.getByRole("tab", { name: "Ledger" }).click(); await expect(page.getByText(/Ledger balanced/)).toBeVisible();
  await page.getByRole("tab", { name: "Commission" }).click(); await expect(page.getByText(/inactive until approved/)).toBeVisible();
});
