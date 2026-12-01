# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: purchase.spec.ts >> customer: discover → buy (sandbox) → authorized download
- Location: e2e/purchase.spec.ts:14:1

# Error details

```
Test timeout of 60000ms exceeded.
```

```
Error: locator.fill: Test timeout of 60000ms exceeded.
Call log:
  - waiting for getByRole('searchbox', { name: 'Search products' })

```

# Page snapshot

```yaml
- generic [active] [ref=e1]:
  - link "Skip to content" [ref=e2] [cursor=pointer]:
    - /url: "#main"
  - banner [ref=e3]:
    - generic [ref=e4]:
      - link "AMW Digital" [ref=e5] [cursor=pointer]:
        - /url: /
      - search [ref=e6]:
        - textbox "Search products" [ref=e7]:
          - /placeholder: Search ebooks, templates, planners…
      - navigation "Main" [ref=e8]:
        - link "Browse" [ref=e9] [cursor=pointer]:
          - /url: /search
        - link "Log in" [ref=e10] [cursor=pointer]:
          - /url: /login
        - link "Sign up" [ref=e11] [cursor=pointer]:
          - /url: /register
        - link "Cart" [ref=e12] [cursor=pointer]:
          - /url: /cart
  - main [ref=e13]:
    - generic [ref=e14]:
      - paragraph [ref=e15]: Digital products, delivered instantly
      - heading "Ebooks, templates and tools — made to use today." [level=1] [ref=e16]
      - paragraph [ref=e17]: Buy once, download securely from your library. Personal and commercial licences, clearly stated on every product.
      - generic [ref=e18]:
        - link "Browse all products" [ref=e19] [cursor=pointer]:
          - /url: /search
        - link "Become a seller" [ref=e20] [cursor=pointer]:
          - /url: /seller
    - region "Categories" [ref=e21]:
      - heading "Shop by category" [level=2] [ref=e22]
      - generic [ref=e23]:
        - link "E-books" [ref=e24] [cursor=pointer]:
          - /url: /search?category=ebooks
        - link "Children's Storybooks" [ref=e25] [cursor=pointer]:
          - /url: /search?category=childrens-storybooks
        - link "Educational Resources" [ref=e26] [cursor=pointer]:
          - /url: /search?category=educational-resources
        - link "Printables" [ref=e27] [cursor=pointer]:
          - /url: /search?category=printables
        - link "Digital Planners" [ref=e28] [cursor=pointer]:
          - /url: /search?category=digital-planners
        - link "Digital Wall Art" [ref=e29] [cursor=pointer]:
          - /url: /search?category=digital-wall-art
        - link "Business Templates" [ref=e30] [cursor=pointer]:
          - /url: /search?category=business-templates
        - link "Excel & Spreadsheet Templates" [ref=e31] [cursor=pointer]:
          - /url: /search?category=spreadsheet-templates
        - link "Financial Calculators" [ref=e32] [cursor=pointer]:
          - /url: /search?category=financial-calculators
        - link "Trading Educational Resources" [ref=e33] [cursor=pointer]:
          - /url: /search?category=trading-education
        - link "Canva Templates" [ref=e34] [cursor=pointer]:
          - /url: /search?category=canva-templates
        - link "Wedding Invitations" [ref=e35] [cursor=pointer]:
          - /url: /search?category=wedding-invitations
        - link "Graphics & Illustrations" [ref=e36] [cursor=pointer]:
          - /url: /search?category=graphics-illustrations
        - link "Fonts & Typography" [ref=e37] [cursor=pointer]:
          - /url: /search?category=fonts-typography
        - link "Software & Applications" [ref=e38] [cursor=pointer]:
          - /url: /search?category=software-apps
        - link "AI Prompts & Workflows" [ref=e39] [cursor=pointer]:
          - /url: /search?category=ai-prompts-workflows
        - link "Video Assets" [ref=e40] [cursor=pointer]:
          - /url: /search?category=video-assets
        - link "Audio Assets" [ref=e41] [cursor=pointer]:
          - /url: /search?category=audio-assets
        - link "Stock Photography" [ref=e42] [cursor=pointer]:
          - /url: /search?category=stock-photography
        - link "Online Courses" [ref=e43] [cursor=pointer]:
          - /url: /search?category=online-courses
        - link "Agricultural Resources" [ref=e44] [cursor=pointer]:
          - /url: /search?category=agricultural-resources
        - link "Productivity Templates" [ref=e45] [cursor=pointer]:
          - /url: /search?category=productivity-templates
        - link "Digital Bundles" [ref=e46] [cursor=pointer]:
          - /url: /search?category=digital-bundles
        - link "Website Templates & UI Kits" [ref=e47] [cursor=pointer]:
          - /url: /search?category=website-templates
        - link "Regional Language Products" [ref=e48] [cursor=pointer]:
          - /url: /search?category=regional-language
    - region "New releases" [ref=e49]:
      - generic [ref=e50]:
        - heading "New releases" [level=2] [ref=e51]
        - link "View all" [ref=e52] [cursor=pointer]:
          - /url: /search?sort=new
      - link "No cover image E-books E2E Fixture Ebook (test data) Test Fixture ₹499.00₹699.0029% off" [ref=e54] [cursor=pointer]:
        - /url: /p/e2e-fixture-ebook-test-data
        - generic "No cover image" [ref=e55]: E2E Fixture Ebook (test data)
        - generic [ref=e56]:
          - text: E-books
          - heading "E2E Fixture Ebook (test data)" [level=3] [ref=e57]
          - text: Test Fixture
          - generic [ref=e58]:
            - text: ₹499.00₹699.00
            - generic [ref=e59]: 29% off
  - contentinfo [ref=e60]:
    - generic [ref=e61]:
      - generic [ref=e62]:
        - text: AMW Digital Marketplace
        - paragraph [ref=e63]: Digital products only. Instant, secure downloads after purchase.
      - generic [ref=e64]:
        - text: Help
        - link "Help centre & contact" [ref=e65] [cursor=pointer]:
          - /url: /help
        - link "Refund policy" [ref=e66] [cursor=pointer]:
          - /url: /legal/refunds
        - link "Copyright complaints" [ref=e67] [cursor=pointer]:
          - /url: /legal/copyright
      - generic [ref=e68]:
        - text: Legal
        - link "Terms of service" [ref=e69] [cursor=pointer]:
          - /url: /legal/terms
        - link "Privacy policy" [ref=e70] [cursor=pointer]:
          - /url: /legal/privacy
        - link "Licences" [ref=e71] [cursor=pointer]:
          - /url: /legal/licenses
```

# Test source

```ts
  1  | import { expect, test } from "@playwright/test";
  2  | import { createHmac } from "crypto";
  3  | 
  4  | const SHOTS = "../screenshots";
  5  | function totp(secret: string): string {
  6  |   const b32 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567"; let bits = ""; for (const c of secret) bits += b32.indexOf(c).toString(2).padStart(5, "0");
  7  |   const key = Buffer.from(bits.match(/.{8}/g)!.map((b) => parseInt(b, 2)));
  8  |   const ctr = Buffer.alloc(8); ctr.writeBigUInt64BE(BigInt(Math.floor(Date.now() / 30000)));
  9  |   const h = createHmac("sha1", key).update(ctr).digest(); const o = h[h.length - 1] & 15;
  10 |   return String(((h.readUInt32BE(o) & 0x7fffffff) % 1_000_000)).padStart(6, "0");
  11 | }
  12 | const noHScroll = async (page: any) => expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1)).toBe(true);
  13 | 
  14 | test("customer: discover → buy (sandbox) → authorized download", async ({ page }, info) => {
  15 |   const tag = info.project.name;
  16 |   await page.goto("/"); await expect(page.getByRole("heading", { name: /Ebooks, templates/ })).toBeVisible();
  17 |   await noHScroll(page); await page.screenshot({ path: `${SHOTS}/${tag}-home.png`, fullPage: true });
> 18 |   await page.getByRole("searchbox", { name: "Search products" }).fill("fixture"); await page.keyboard.press("Enter");
     |                                                                  ^ Error: locator.fill: Test timeout of 60000ms exceeded.
  19 |   await expect(page.getByRole("heading", { name: /E2E Fixture Ebook/ })).toBeVisible(); await noHScroll(page);
  20 |   await page.screenshot({ path: `${SHOTS}/${tag}-search.png` });
  21 |   await page.getByRole("link", { name: /E2E Fixture Ebook/ }).first().click();
  22 |   await expect(page.getByRole("heading", { level: 1 })).toContainText("E2E Fixture Ebook"); await expect(page.getByText("₹499.00").first()).toBeVisible(); await noHScroll(page);
  23 |   await page.screenshot({ path: `${SHOTS}/${tag}-product.png`, fullPage: true });
  24 |   // unauthenticated: protected area redirects to login
  25 |   await page.getByRole("button", { name: "Add to cart" }).click(); await expect(page).toHaveURL(/login/);
  26 |   const email = `buyer-${tag}-${Date.now()}@example.com`;
  27 |   await page.goto("/register"); await page.getByLabel("Email").fill(email); await page.getByLabel(/Password/).fill("a-strong-password-1"); await page.getByRole("button", { name: "Sign up" }).click();
  28 |   await page.waitForURL("/"); await page.goto("/search?q=fixture"); await page.getByRole("link", { name: /E2E Fixture Ebook/ }).first().click();
  29 |   await page.getByRole("button", { name: "Add to cart" }).click(); await expect(page).toHaveURL(/cart/);
  30 |   await expect(page.getByText("E2E Fixture Ebook (test data)")).toBeVisible(); await page.screenshot({ path: `${SHOTS}/${tag}-cart.png` });
  31 |   await page.getByRole("button", { name: "Checkout" }).click(); await expect(page.getByText(/Sandbox mode/)).toBeVisible(); await noHScroll(page);
  32 |   await page.screenshot({ path: `${SHOTS}/${tag}-checkout-sandbox.png` });
  33 |   await page.getByRole("button", { name: "Complete sandbox payment" }).click(); await expect(page).toHaveURL(/library/);
  34 |   await expect(page.getByText("fixture.pdf")).toBeVisible(); await noHScroll(page); await page.screenshot({ path: `${SHOTS}/${tag}-library.png` });
  35 |   const [dl] = await Promise.all([page.waitForEvent("download"), page.getByRole("button", { name: /fixture.pdf/ }).click()]);
  36 |   expect(dl.suggestedFilename()).toBe("fixture.pdf");
  37 |   const path = await dl.path(); const fs = await import("fs"); expect(fs.readFileSync(path!).subarray(0, 5).toString()).toBe("%PDF-");
  38 | });
  39 | 
  40 | test("admin: MFA login and control centre", async ({ page }, info) => {
  41 |   const tag = info.project.name;
  42 |   await page.goto("/login"); await page.getByLabel("Email").fill("admin@example.com"); await page.getByLabel("Password").fill("e2e-admin-password");
  43 |   await page.getByRole("button", { name: "Log in" }).click(); await expect(page.getByLabel("One-time code")).toBeVisible();
  44 |   await page.getByLabel("One-time code").fill(totp("JBSWY3DPEHPK3PXP")); await page.getByRole("button", { name: "Log in" }).click(); await page.waitForURL("/");
  45 |   await page.goto("/admin"); await expect(page.getByRole("heading", { name: "Admin control centre" })).toBeVisible(); await expect(page.getByText("Customers")).toBeVisible();
  46 |   await noHScroll(page); await page.screenshot({ path: `${SHOTS}/${tag}-admin-overview.png`, fullPage: true });
  47 |   await page.getByRole("tab", { name: "Ledger" }).click(); await expect(page.getByText(/Ledger balanced/)).toBeVisible();
  48 |   await page.getByRole("tab", { name: "Commission" }).click(); await expect(page.getByText(/inactive until approved/)).toBeVisible();
  49 | });
  50 | 
```