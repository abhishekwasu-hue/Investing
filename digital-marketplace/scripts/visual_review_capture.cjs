// Full visual review capture: real browser (Playwright/Chromium) against the locally running app, three viewports, isolated test accounts.
// Usage (from digital-marketplace/frontend): NODE_PATH=node_modules CHROMIUM_PATH=... node ../scripts/visual_review_capture.cjs   (needs /tmp/review_seed.json from scripts/review_seed.py)
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path"), crypto = require("crypto");
const BASE = process.env.REVIEW_BASE || "http://localhost:3000";
const OUT = path.resolve(__dirname, "..", "screenshots", "complete-visual-review");
const seed = JSON.parse(fs.readFileSync("/tmp/review_seed.json", "utf8"));
const A = seed.accounts, PW = A.customer[1];
const VPS = [
  { key: "desktop", tag: "desktop-1920x1080", w: 1920, h: 1080, dsf: 1, mobile: false },
  { key: "tablet", tag: "tablet-820x1180", w: 820, h: 1180, dsf: 1, mobile: true },
  { key: "mobile", tag: "mobile-390x844", w: 390, h: 844, dsf: 2, mobile: true },
];
const totp = (secret) => { const b32 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567"; let bits = ""; for (const c of secret) bits += b32.indexOf(c).toString(2).padStart(5, "0");
  const key = Buffer.from(bits.match(/.{8}/g).map((b) => parseInt(b, 2))); const ctr = Buffer.alloc(8); ctr.writeBigUInt64BE(BigInt(Math.floor(Date.now() / 30000)));
  const h = crypto.createHmac("sha1", key).update(ctr).digest(); const o = h[h.length - 1] & 15; return String(((h.readUInt32BE(o) & 0x7fffffff) % 1000000)).padStart(6, "0"); };
const PLACEHOLDER = /(placeholder|lorem ipsum|todo\b|coming soon|draft pending|pending (professional )?legal review|not legally reviewed|not yet in force|not yet approved|sandbox sample|\(test seller\)|sandbox mode)/i;
const ONLY = (process.env.ONLY || "").split(",").filter(Boolean);
const OLD = ONLY.length && fs.existsSync(path.join(OUT, "manifest.json")) ? JSON.parse(fs.readFileSync(path.join(OUT, "manifest.json"), "utf8")) : null;
const manifest = []; const findings = [];
let seq = 0;

async function settle(page) {
  await page.waitForLoadState("networkidle").catch(() => {});
  await page.evaluate(async () => { await document.fonts?.ready; const h = document.body.scrollHeight; for (let y = 0; y < h; y += 500) { window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 60)); } window.scrollTo(0, 0); });
  await page.evaluate(async () => { await Promise.all([...document.images].map((i) => i.complete ? 0 : new Promise((r) => { i.onload = i.onerror = r; setTimeout(r, 4000); }))); });
  await page.waitForTimeout(350);
}
function fileFor(spec, vp) {
  const base = `${spec.id}__${vp.tag}.png`;
  if (spec.state) return path.join("10-Additional-States", base);
  if (vp.key === "desktop") return path.join(spec.cat, base);
  return path.join(vp.key === "tablet" ? "09-Tablet" : "08-Mobile", spec.cat, base);
}
async function capture(page, spec, vp, status, extra = {}) {
  const rel = fileFor(spec, vp); const abs = path.join(OUT, rel); fs.mkdirSync(path.dirname(abs), { recursive: true });
  await page.screenshot({ path: abs, fullPage: true, animations: "disabled" });
  const m = await page.evaluate(() => ({ title: document.title, h1: document.querySelector("h1")?.textContent?.trim() || "", overflow: document.documentElement.scrollWidth > window.innerWidth + 1, text: document.body.innerText || "", height: document.documentElement.scrollHeight }));
  const ph = (m.text.match(PLACEHOLDER) || [])[0] || null;
  const rec = { n: ++seq, id: spec.id, page: spec.page, cat: spec.cat, name: spec.name, route: spec.route, url: spec.url || spec.route, role: spec.role, purpose: spec.purpose, state: !!spec.state, viewport: vp.key, size: `${vp.w}x${vp.h}`, file: rel.split(path.sep).join("/"),
    http: status, h1: m.h1, overflow: m.overflow, placeholder: ph, height: m.height, ...extra };
  if (OLD) { const o = OLD.screenshots.find((x) => x.id === spec.id && x.viewport === vp.key); if (o) rec.n = o.n; }
  manifest.push(rec); return rec;
}
async function run() {
  // preflight: the storefront must show the REVIEW data (stale Next.js fetch caches from older test databases have bitten before)
  for (let i = 0; i < 3; i++) await fetch(BASE + "/").then((r) => r.text());
  const homeHtml = await (await fetch(BASE + "/")).text();
  if (/E2E Cat|UI Created|E2E Fixture|Headline (desktop|tablet|mobile)/.test(homeHtml) || !/Sandbox sample/.test(homeHtml)) throw new Error("storefront is not serving the review database (stale cache or wrong backend)");
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH || "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome", args: ["--no-sandbox"] });
  for (const vp of VPS) {
    const mk = async (extra = {}) => { const ctx = await browser.newContext({ viewport: { width: vp.w, height: vp.h }, deviceScaleFactor: vp.dsf, isMobile: vp.mobile, hasTouch: vp.mobile, ...extra });
      const page = await ctx.newPage(); page.__errs = []; page.__bad = [];
      page.on("pageerror", (e) => page.__errs.push("pageerror: " + String(e).slice(0, 160)));
      page.on("console", (m) => { if (m.type() === "error") page.__errs.push("console: " + m.text().slice(0, 160)); });
      page.on("response", (r) => { const u = r.url().replace(BASE, ""); if (r.status() >= 400 && !/favicon/.test(u)) page.__bad.push(`${r.status()} ${u.slice(0, 80)}`); });
      return { ctx, page }; };
    const login = async (ctx, email, pw, otp) => { const r = await ctx.request.post(BASE + "/api/auth/login", { data: { email, password: pw, ...(otp ? { otp } : {}) } }); if (!r.ok()) throw new Error("login failed " + email + " " + r.status()); };
    const anon = await mk(), cust = await mk(), sell = await mk(), admin = await mk(), buyer2 = await mk(), unver = await mk();
    if (!ONLY.length) { await login(cust.ctx, ...A.customer); await login(sell.ctx, ...A.seller); await login(admin.ctx, A.admin[0], A.admin[1], totp(A.admin[2])); await login(buyer2.ctx, ...A.customer2); await login(unver.ctx, ...A.unverified); }

    const shot = async (who, spec, prepare) => {
      if (ONLY.length && !ONLY.includes(spec.id)) return;
      const p = who.page; p.__errs.length = 0; p.__bad.length = 0;
      let status = 0; try {
        const resp = await p.goto(BASE + spec.route, { waitUntil: "domcontentloaded", timeout: 45000 }); status = resp ? resp.status() : 0;
        if (prepare) await prepare(p);
        await settle(p);
      } catch (e) { findings.push({ id: spec.id, vp: vp.key, issue: "navigation/prepare failed: " + String(e).slice(0, 200) }); }
      const rec = await capture(p, spec, vp, status, { errors: [...new Set(p.__errs)].slice(0, 4), badRequests: [...new Set(p.__bad)].slice(0, 6) });
      return rec;
    };
    const S = (cat, id, page, name, route, role, purpose, state = false) => ({ cat, id, page, name, route, role, purpose, state });
    const click = async (p, sel, opt) => { await p.locator(sel).first().click(opt); };

    // ---------- 01 Storefront ----------
    await shot(anon, S("01-Storefront", "home", "P01", "Home", "/", "Public", "Hero with the real EB001–EB010 covers, featured set, categories, trust strip, language switcher"));
    await shot(anon, S("01-Storefront", "search", "P02", "Browse and search", "/search", "Public", "All products with filters (category, price, rating, sort)"));
    await shot(anon, S("01-Storefront", "search-results", "P02", "Search results: “business”", "/search?q=business", "Public", "Results for a query"));
    await shot(anon, S("01-Storefront", "search-sorted-rating", "P02", "Search sorted by rating", "/search?sort=rating", "Public", "Sort by rating"));
    await shot(anon, S("01-Storefront", "category-bundles", "P03", "Category: Digital Bundles", "/category/digital-bundles", "Public", "Category page containing the Business E-book Set"));
    await shot(anon, S("01-Storefront", "category-templates", "P03", "Category: Business Templates", "/category/business-templates", "Public", "Category page with a (sandbox) seller product"));
    await shot(anon, S("01-Storefront", "product-set", "P04", "Product: Business E-book Set (EB001–EB010)", `/p/${seed.set_slug}`, "Public", "Bundle product page: ₹499 / ₹2,000, ten covers, formats, sample links, reviews"));
    await shot(anon, S("01-Storefront", "product-sandbox-planner", "P04", "Product: Sandbox sample — Weekly Planner", "/p/sandbox-sample-weekly-planner", "Public", "Single product page (test seller product, no cover)"));
    await shot(anon, S("01-Storefront", "shop", "P05", "Seller shop: Sandbox Studio (test seller)", `/shop/${seed.shop_slug}`, "Public", "Public seller shop page"));

    // ---------- 05 Authentication ----------
    await shot(anon, S("05-Authentication", "login", "P12", "Log in", "/login", "Public", "Email + password login"));
    await shot(anon, S("05-Authentication", "register", "P13", "Create account", "/register", "Public", "Registration form"));
    await shot(anon, S("05-Authentication", "forgot", "P14", "Reset password — step 1", "/forgot", "Public", "Request a reset code"));
    await shot(anon, S("05-Authentication", "verify-email-ok", "P15", "Verify e-mail — valid link", `/verify-email?token=${encodeURIComponent(seed.verify_token)}`, "Public", "Result page after clicking the e-mailed verification link"));
    await shot(anon, S("05-Authentication", "verify-email-invalid", "P15", "Verify e-mail — invalid link", "/verify-email?token=invalid", "Public", "Invalid/expired link message", true));
    await shot(anon, S("05-Authentication", "verify-email-missing", "P15", "Verify e-mail — no token", "/verify-email", "Public", "Page opened without a token", true));
    // state: login errors / OTP step / register validation / forgot step 2
    await shot(anon, S("05-Authentication", "login-wrong-password", "P12", "Log in — wrong password", "/login", "Public", "Error message after a failed login", true), async (p) => { await p.getByLabel("Email").fill("customer@example.com"); await p.getByLabel("Password").fill("wrong-password-123"); await p.getByRole("button", { name: /log in/i }).click(); await p.waitForTimeout(900); });
    await shot(anon, S("05-Authentication", "login-mfa-step", "P12", "Log in — one-time code (admin MFA)", "/login", "Public", "Second step for accounts with MFA", true), async (p) => { await p.getByLabel("Email").fill(A.admin[0]); await p.getByLabel("Password").fill(A.admin[1]); await p.getByRole("button", { name: /log in/i }).click(); await p.getByLabel("One-time code").waitFor(); });
    await shot(anon, S("05-Authentication", "register-validation", "P13", "Create account — validation error", "/register", "Public", "Short password rejected", true), async (p) => { await p.getByLabel("Email").fill("someone@example.com"); await p.getByLabel(/Password/).fill("short"); await p.getByRole("button", { name: /sign up/i }).click(); await p.waitForTimeout(700); });
    await shot(anon, S("05-Authentication", "forgot-step2", "P14", "Reset password — step 2 (enter code)", "/forgot", "Public", "Code + new password step", true), async (p) => { await p.getByLabel("Email").fill("customer@example.com"); await p.getByRole("button", { name: /send reset code/i }).click(); await p.getByLabel(/Reset code/).waitFor(); });

    // ---------- 07 Legal & support ----------
    await shot(anon, S("07-Legal-Support", "help", "P17", "Help centre", "/help", "Public", "FAQ and support ticket form"));
    for (const [id, pg, nm] of [["terms", "P18", "Terms of service"], ["privacy", "P19", "Privacy policy"], ["refunds", "P20", "Refund policy"], ["licenses", "P21", "Licences"], ["copyright", "P22", "Copyright complaints"]])
      await shot(anon, S("07-Legal-Support", "legal-" + id, pg, nm, "/legal/" + id, "Public", "Legal page (draft pending professional legal review)"));
    await shot(anon, S("07-Legal-Support", "help-ticket-sent", "P17", "Help — ticket submitted", "/help", "Public", "Confirmation after sending a support ticket", true), async (p) => { const f = p.locator("form").first(); const inputs = f.locator("input,textarea"); const n = await inputs.count(); for (let i = 0; i < n; i++) { const el = inputs.nth(i); const type = await el.getAttribute("type"); const tag = await el.evaluate((e) => e.tagName); if (type === "email") await el.fill("visitor@example.com"); else if (tag === "TEXTAREA") await el.fill("Sandbox question: do you provide a GST invoice?"); else if (!type || type === "text") await el.fill("Pre-sale question"); } await f.getByRole("button").first().click().catch(() => {}); await p.waitForTimeout(900); });

    // ---------- 02 Customer ----------
    await shot(cust, S("02-Customer", "account", "P07", "My account", "/account", "Customer", "Profile, change password, order history"));
    await shot(cust, S("02-Customer", "library", "P08", "My library", "/library", "Customer", "Purchased products and secure download buttons (set + 10 books, 52 files)"));
    await shot(cust, S("02-Customer", "order-detail", "P09", "Order detail (paid)", `/orders/${seed.order_set}`, "Customer", "Order confirmation with items, totals and the not-a-tax-invoice notice"));
    await shot(cust, S("02-Customer", "wishlist", "P06", "Wishlist", "/wishlist", "Customer", "Saved products"));
    await shot(cust, S("02-Customer", "product-set-owned", "P04", "Product page as an owner (purchased)", `/p/${seed.set_slug}`, "Customer", "Product page when the customer already owns it", true));
    await shot(cust, S("02-Customer", "order-failed", "P09", "Order detail (payment failed)", `/orders/${seed.order_failed}`, "Customer", "Order whose sandbox payment failed: no access granted", true));
    await shot(buyer2, S("02-Customer", "order-refunded", "P09", "Order detail (refunded)", `/orders/${seed.order_refunded}`, "Customer", "Refunded order", true));
    await shot(unver, S("02-Customer", "account-unverified", "P07", "My account — e-mail not verified", "/account", "Customer", "Account with the verification banner / resend link", true));

    // ---------- 06 Checkout (fresh customer per viewport) ----------
    const fl = await mk(); const email = `flow-${vp.key}-${Date.now()}@example.com`;
    await fl.ctx.request.post(BASE + "/api/auth/register", { data: { email, password: PW } }); await login(fl.ctx, email, PW);
    await shot(fl, S("06-Checkout", "cart-empty", "P16", "Cart — empty", "/cart", "Customer", "Empty cart state", true));
    await fl.ctx.request.post(BASE + "/api/cart", { data: { product_id: seed.set_id }, headers: { "x-csrf-token": (await fl.ctx.cookies()).find((c) => c.name === "amw_csrf")?.value || "" } });
    await shot(fl, S("06-Checkout", "cart", "P16", "Cart", "/cart", "Customer", "Cart with the set: ₹499 (compare-at ₹2,000), coupon field, Checkout button"));
    await shot(fl, S("06-Checkout", "checkout-sandbox", "P16", "Checkout — sandbox payment panel", "/cart", "Customer", "Sandbox mode panel after pressing Checkout (no real money)"), async (p) => { await p.getByRole("button", { name: "Checkout" }).click(); await p.getByText(/Sandbox mode/).waitFor(); });
    await shot(fl, S("06-Checkout", "payment-failed", "P16", "Checkout — failed payment", "/cart", "Customer", "Result of a simulated failed payment (no access granted)", true), async (p) => { await p.getByRole("button", { name: "Checkout" }).click(); await p.getByText(/Sandbox mode/).waitFor(); await p.getByRole("button", { name: "Simulate failed payment" }).click(); await p.getByText(/no access was granted/).waitFor(); });
    if (!ONLY.length) { await fl.page.goto(BASE + "/cart"); await fl.page.getByRole("button", { name: "Checkout" }).click(); await fl.page.getByRole("button", { name: "Complete sandbox payment" }).click(); await fl.page.waitForURL(/library/); }
    await shot(fl, S("06-Checkout", "payment-success-library", "P08", "After successful payment → library", "/library", "Customer", "Landing page after a successful sandbox payment"));
    await shot(fl, S("10-Additional-States", "library-new-customer-order", "P09", "Order confirmation (new purchase)", "/account", "Customer", "Account page listing the new order", true));

    // ---------- 03 Seller ----------
    await shot(sell, S("03-Seller", "seller-dashboard", "P10", "Seller dashboard", "/seller", "Seller", "Shop status, new-product form, shop & bulk tools, products, orders with commission, reviews"));
    await shot(buyer2, S("03-Seller", "seller-onboarding", "P10", "Seller — not registered yet", "/seller", "Customer", "'Sell on AMW' onboarding for a user without a shop", true));

    // ---------- 04 Admin ----------
    const TABS = ["Overview", "Products", "Orders", "Business", "Moderation", "Sellers", "Commission", "Categories", "Homepage", "Coupons", "Support", "System", "Ledger", "Audit"];
    await admin.page.goto(BASE + "/admin"); await admin.page.getByRole("heading", { name: "Admin control centre" }).waitFor();
    for (const t of ONLY.length ? [] : TABS) {
      const spec = S("04-Admin", "admin-" + t.toLowerCase(), "P11", `Admin — ${t}`, "/admin", "Admin (super_admin, MFA)", `Admin control centre, tab “${t}”`);
      const p = admin.page; p.__errs.length = 0; p.__bad.length = 0;
      await p.goto(BASE + "/admin", { waitUntil: "domcontentloaded" }); await p.getByRole("tab", { name: t, exact: true }).click(); await settle(p);
      await capture(p, spec, vp, 200, { tab: t, errors: [...new Set(p.__errs)].slice(0, 4), badRequests: [...new Set(p.__bad)].slice(0, 6) });
    }
    if (!ONLY.length) { const p = admin.page; await p.goto(BASE + "/admin"); await p.getByRole("tab", { name: "Products", exact: true }).click(); await settle(p);
      await p.evaluate(() => document.querySelectorAll("details").forEach((d) => (d.open = true))); await p.waitForTimeout(300);
      await capture(p, S("10-Additional-States", "admin-products-blockers-open", "P11", "Admin — Products with publication blockers expanded", "/admin", "Admin", "Drafts EB001–EB010 and their publication blockers (the real draft state)", true), vp, 200, { tab: "Products" }); }
    await shot(cust, S("10-Additional-States", "admin-as-customer", "P11", "Admin area opened by a customer", "/admin", "Customer", "What a non-staff user sees on /admin", true));
    await shot(anon, S("10-Additional-States", "account-logged-out", "P07", "Account page logged out", "/account", "Public", "Protected page without a session", true));
    await shot(anon, S("10-Additional-States", "library-logged-out", "P08", "Library logged out", "/library", "Public", "Protected page without a session", true));

    // ---------- 10 Additional states ----------
    await shot(anon, S("10-Additional-States", "search-no-results", "P02", "Search — no results", "/search?q=zzzznomatch", "Public", "Empty search state", true));
    await shot(anon, S("10-Additional-States", "category-empty-ebooks", "P03", "Category with no published products (ebooks)", "/category/ebooks", "Public", "Empty category state: the ten books are unpublished drafts", true));
    await shot(anon, S("10-Additional-States", "not-found-route", "—", "404 — unknown route", "/does-not-exist", "Public", "Default Next.js 404 (no custom not-found page implemented)", true));
    await shot(anon, S("10-Additional-States", "not-found-product", "P04", "404 — unknown product", "/p/does-not-exist", "Public", "Product slug that does not exist (also what a draft book returns)", true));
    await shot(anon, S("10-Additional-States", "not-found-draft-book", "P04", "404 — EB002 draft product (unpublished)", "/p/ai-for-small-business-owners", "Public", "A real draft book is not public", true));
    await shot(anon, S("10-Additional-States", "not-found-legal", "P18", "404 — unknown legal page", "/legal/unknown", "Public", "Unknown legal slug", true));
    await shot(anon, S("10-Additional-States", "robots-txt", "—", "robots.txt", "/robots.txt", "Public", "Non-HTML route (crawler rules)", true));
    await shot(anon, S("10-Additional-States", "sitemap-xml", "—", "sitemap.xml", "/sitemap.xml", "Public", "Non-HTML route (published products only)", true));
    for (const [code, nm] of (ONLY.length ? [] : [["mr", "Marathi"], ["ar", "Arabic (right-to-left)"], ["ja", "Japanese"]])) {
      const l = await mk(); await l.ctx.addCookies([{ name: "amw_lang", value: code, url: BASE }]);
      await shot(l, S("10-Additional-States", "home-lang-" + code, "P01", `Home in ${nm}`, "/", "Public", `Storefront in ${nm} (machine-drafted, unreviewed translation; dashboards stay English)`, true));
      await shot(l, S("10-Additional-States", "product-lang-" + code, "P04", `Product page in ${nm}`, `/p/${seed.set_slug}`, "Public", `Product page in ${nm}; product content itself is not translated`, true));
      await l.ctx.close();
    }
    await fl.ctx.close(); for (const w of [anon, cust, sell, admin, buyer2, unver]) await w.ctx.close();
  }
  await browser.close();
  let outShots = manifest, outFind = findings;
  if (OLD) { const ids = new Set(manifest.map((m) => m.id + "|" + m.viewport)); outShots = OLD.screenshots.filter((x) => !ids.has(x.id + "|" + x.viewport)).concat(manifest).sort((a, b) => a.n - b.n); outFind = (OLD.findings || []).filter((f) => !ONLY.includes(f.id)).concat(findings); }
  fs.writeFileSync(path.join(OUT, "manifest.json"), JSON.stringify({ generated: new Date().toISOString(), base: BASE, viewports: VPS, screenshots: outShots, findings: outFind }, null, 1));
  console.log("screenshots:", manifest.length, "findings:", findings.length);
}
run().catch((e) => { console.error(e); process.exit(1); });
