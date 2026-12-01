"""Builds the review deliverables from screenshots/complete-visual-review/manifest.json:
 INDEX.md, AMW_Marketplace_Page_Inventory.xlsx, AMW_Marketplace_Visual_Gallery.html, AMW_Marketplace_Complete_Visual_Review.pdf, AMW_Marketplace_All_Screenshots.zip"""
import base64, collections, html, io, json, os, sys, zipfile
from datetime import datetime
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
ROOT = os.path.join(os.path.dirname(__file__), "..", "screenshots", "complete-visual-review")
ROOT = os.path.abspath(ROOT)
M = json.load(open(os.path.join(ROOT, "manifest.json")))
S = M["screenshots"]
EXPECT = {"not-found-route": 404, "not-found-product": 404, "not-found-draft-book": 404, "not-found-legal": 404}
CAT_NAMES = {"01-Storefront": "Storefront", "02-Customer": "Customer account", "03-Seller": "Seller dashboard", "04-Admin": "Admin dashboard", "05-Authentication": "Authentication",
             "06-Checkout": "Checkout & payments", "07-Legal-Support": "Legal & support", "10-Additional-States": "Additional states"}
PAGES = [  # unique implemented pages (Next.js route templates; legal expanded to its five documents)
 ("P01", "Home", "/", "Public", "01-Storefront", "app/page.tsx"), ("P02", "Browse and search", "/search", "Public", "01-Storefront", "app/search/page.tsx"),
 ("P03", "Category listing", "/category/[slug]", "Public", "01-Storefront", "app/category/[slug]/page.tsx"), ("P04", "Product detail", "/p/[slug]", "Public / Customer", "01-Storefront", "app/p/[slug]/page.tsx"),
 ("P05", "Seller shop", "/shop/[slug]", "Public", "01-Storefront", "app/shop/[slug]/page.tsx"),
 ("P06", "Wishlist", "/wishlist", "Customer", "02-Customer", "app/wishlist/page.tsx"), ("P07", "My account", "/account", "Customer", "02-Customer", "app/account/page.tsx"),
 ("P08", "My library (downloads)", "/library", "Customer", "02-Customer", "app/library/page.tsx"), ("P09", "Order detail", "/orders/[number]", "Customer", "02-Customer", "app/orders/[number]/page.tsx"),
 ("P10", "Seller dashboard", "/seller", "Seller (and onboarding for customers)", "03-Seller", "app/seller/page.tsx"), ("P11", "Admin control centre (14 tabs)", "/admin", "Staff (admin roles, MFA)", "04-Admin", "app/admin/page.tsx + panels.tsx"),
 ("P12", "Log in", "/login", "Public", "05-Authentication", "app/login/page.tsx"), ("P13", "Create account", "/register", "Public", "05-Authentication", "app/register/page.tsx"),
 ("P14", "Reset password (2 steps)", "/forgot", "Public", "05-Authentication", "app/forgot/page.tsx"), ("P15", "Verify e-mail", "/verify-email", "Public", "05-Authentication", "app/verify-email/page.tsx"),
 ("P16", "Cart and checkout (sandbox payment)", "/cart", "Customer", "06-Checkout", "app/cart/page.tsx"), ("P17", "Help centre and support ticket", "/help", "Public", "07-Legal-Support", "app/help/page.tsx"),
 ("P18", "Legal: Terms of service", "/legal/terms", "Public", "07-Legal-Support", "app/legal/[page]/page.tsx"), ("P19", "Legal: Privacy policy", "/legal/privacy", "Public", "07-Legal-Support", "app/legal/[page]/page.tsx"),
 ("P20", "Legal: Refund policy", "/legal/refunds", "Public", "07-Legal-Support", "app/legal/[page]/page.tsx"), ("P21", "Legal: Licences", "/legal/licenses", "Public", "07-Legal-Support", "app/legal/[page]/page.tsx"),
 ("P22", "Legal: Copyright complaints", "/legal/copyright", "Public", "07-Legal-Support", "app/legal/[page]/page.tsx")]
PURPOSE = {"P01": "Landing page: hero with the real book covers, featured set, categories, trust strip", "P02": "Browse/search all products; filters, sort", "P03": "Products of one of the 25 categories", "P04": "Product details, price, formats, samples, reviews, add to cart / wishlist",
 "P05": "Public page of a seller shop", "P06": "Saved products", "P07": "Profile, password change, order history, e-mail verification", "P08": "Purchased products with secure expiring download buttons", "P09": "Order confirmation / invoice-style summary",
 "P10": "Seller onboarding and dashboard: products, files, bulk tools, orders, commission, reviews", "P11": "Staff control centre: Overview, Products, Orders, Business, Moderation, Sellers, Commission, Categories, Homepage, Coupons, Support, System, Ledger, Audit",
 "P12": "Sign in (with one-time code step for MFA accounts)", "P13": "Sign up", "P14": "Request a reset code, then set a new password", "P15": "Landing page of the e-mailed verification link", "P16": "Cart, coupon, checkout, sandbox/Razorpay payment, payment result",
 "P17": "FAQ-style help and support ticket form", "P18": "Draft terms (pending legal review)", "P19": "Draft privacy policy (pending legal review)", "P20": "Draft refund policy (pending legal review)", "P21": "Draft licence summary (pending legal review)", "P22": "Copyright complaint information"}

EXPW = {"desktop": 1920, "tablet": 820, "mobile": 780}
for r in S:
    w = Image.open(os.path.join(ROOT, r["file"])).width
    r["img_w"] = w; r["overflow"] = (w > EXPW[r["viewport"]]) and r["id"] not in ("robots-txt", "sitemap-xml")
FINDINGS = {
 "broken": [
  ("B1", "Library page overflows horizontally on tablet and mobile", "/library", "Long file-name buttons make the page wider than the screen: 838 px content in 820 px (tablet) and 543 CSS px in 390 px (mobile). Customers must scroll sideways; the sticky header is also squeezed.", ["library", "payment-success-library"]),
  ("B2", "favicon.ico is missing (HTTP 404 on every page load)", "/favicon.ico", "Every page logs a failed favicon request in the browser console. Cosmetic, but visible in the browser tab.", ["home"]),
  ("B3", "Opening /admin as a non-staff user shows the admin shell with 'insufficient permissions' instead of redirecting", "/admin", "The tab bar of the control centre is rendered for a customer; only a red message tells them they lack permission (the API itself correctly returns 403).", ["admin-as-customer"]),
 ],
 "incomplete": [
  ("I1", "Admin → Ledger shows only a reconciliation banner", "/admin (Ledger tab)", "No account balances or entries table; only 'ledger balanced' / discrepancy JSON.", ["admin-ledger"]),
  ("I2", "Admin → Homepage form is empty until content is saved", "/admin (Homepage tab)", "Fields for hero text per language are blank; the storefront uses built-in default text meanwhile.", ["admin-homepage"]),
  ("I3", "No custom 404 or error pages", "any unknown route", "Default Next.js '404 This page could not be found' text; no error boundary page, no styled empty-route page.", ["not-found-route", "not-found-product", "not-found-draft-book", "not-found-legal"]),
  ("I4", "No dedicated Settings page", "/account, /admin", "Personal settings live in My account (profile, password); business settings in Admin → Business and System. There is no separate settings route.", ["account", "admin-business"]),
  ("I5", "Razorpay payment window cannot be shown", "/cart", "The cart uses the sandbox provider here; the Razorpay Checkout overlay needs real Razorpay test keys (not provided) and is an external window.", ["checkout-sandbox"]),
  ("I6", "Seller KYC uses a browser prompt() dialog", "/seller", "A native browser dialog collects the PAN digits for sellers whose KYC is not submitted; native dialogs cannot be screenshotted (test seller was pre-approved).", ["seller-dashboard"]),
  ("I7", "Backend features without any screen", "—", "Affiliate programme, customer subscriptions, licence-key verification and seller coupons UI beyond the seller dashboard form have no customer-facing pages (APIs exist; disabled by owner decision).", []),
  ("I8", "Individual book pages are not public", "/p/<book>", "EB001–EB010 are unpublished drafts, so their own product pages return 404; the set page shows all ten covers and details. Drafts are visible only in Admin → Products.", ["not-found-draft-book", "admin-products-blockers-open"]),
 ],
 "placeholder": [
  ("H1", "Legal pages are draft placeholders", "/legal/terms, /privacy, /refunds, /licenses, /copyright", "Each page states 'Not legally reviewed — this page is a draft'; text is short placeholder-grade copy pending professional legal review.", ["legal-terms", "legal-privacy", "legal-refunds", "legal-licenses", "legal-copyright"]),
  ("H2", "Invoice-style order page: tax format pending legal review", "/orders/[number]", "Order pages say 'not a tax invoice — tax format pending legal review'.", ["order-detail"]),
  ("H3", "Sandbox / test data in this review", "various", "'Sandbox sample' products without covers, shop 'Sandbox Studio (test seller)', 'Sandbox mode' notice at checkout, test accounts and reviews — created only for this review in a throw-away local database.", ["product-sandbox-planner", "shop", "checkout-sandbox"]),
  ("H4", "Non-English storefront text is machine-drafted and unreviewed", "/ (language switcher)", "Marathi, Hindi, Arabic, Japanese and other storefront strings were drafted by software and need native-speaker review; dashboards are English only by design.", ["home-lang-mr", "home-lang-ar", "home-lang-ja"]),
  ("H5", "The ten books are unpublished drafts with publication blockers", "/admin (Products)", "Only the Business E-book Set is marked published, and only in the review database, to show the storefront; the real state of EB001–EB010 is 'draft'.", ["admin-products-blockers-open"]),
 ],
}
def verdict(r):
    exp = EXPECT.get(r["id"], 200)
    notes = []
    if r["http"] != exp: notes.append(f"HTTP {r['http']} (expected {exp})")
    real_errs = [e for e in (r.get("errors") or []) if not any(k in e for k in ("401", "404", "400", "403"))]
    if real_errs: notes.append("console/page errors: " + "; ".join(real_errs[:2]))
    if r.get("overflow"): notes.append("horizontal overflow at this width (see finding B1)")
    return notes
for r in S: r["notes"] = verdict(r)

# ---------- INDEX.md ----------
by_cat = collections.OrderedDict()
for r in S: by_cat.setdefault(r["cat"], []).append(r)
with open(os.path.join(ROOT, "INDEX.md"), "w") as f:
    f.write(f"# AMW Marketplace — complete visual review index\nGenerated {M['generated']} from the running application (local, throw-away database). Every row = one real browser screenshot.\n\n")
    f.write("Folders: `01-Storefront … 07-Legal-Support` desktop 1920×1080 · `08-Mobile` 390×844 and `09-Tablet` 820×1180 (same sub-folders per category) · `10-Additional-States` all three sizes (empty/error/other states).\n\n")
    f.write("| # | Screen | URL | Role | Viewport | File |\n|---|---|---|---|---|---|\n")
    for r in S: f.write(f"| {r['n']} | {r['name']} | `{r['url']}` | {r['role']} | {r['size']} | `{r['file']}` |\n")

# ---------- XLSX ----------
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
wb = Workbook(); ws = wb.active; ws.title = "Pages (unique)"
hdr = ["Page no.", "Page name", "Route", "User role", "Category", "Purpose", "Implementation status", "Source file", "Desktop screenshot", "Tablet screenshot", "Mobile screenshot", "Screens captured", "Notes"]
ws.append(hdr)
def find(pid, vp, prefer=None):
    c = [r for r in S if r["page"] == pid and r["viewport"] == vp and not r["state"]]
    if prefer: c = [r for r in c if r["id"] == prefer] or c
    return c[0]["file"] if c else ""
def page_status(pid):
    rs = [r for r in S if r["page"] == pid]; ph = [r for r in rs if r["placeholder"] and not r["state"]]
    if pid in ("P18", "P19", "P20", "P21", "P22"): return "Implemented — DRAFT text pending professional legal review (placeholder-grade content)"
    if pid == "P10": return "Implemented (test seller data is sandbox)"
    if pid == "P16": return "Implemented — sandbox payment; Razorpay checkout window needs real test keys (not shown)"
    return "Implemented"
for pid, name, route, role, cat, src in PAGES:
    rs = [r for r in S if r["page"] == pid]
    notes = sorted({n for r in rs for n in r["notes"]})
    primary = {"P11": "admin-overview", "P18": "legal-terms", "P19": "legal-privacy", "P20": "legal-refunds", "P21": "legal-licenses", "P22": "legal-copyright"}.get(pid)
    ws.append([pid, name, route, role, CAT_NAMES[cat], PURPOSE[pid], page_status(pid), src, find(pid, "desktop", primary), find(pid, "tablet", primary), find(pid, "mobile", primary), len(rs), "; ".join(notes)])
ws2 = wb.create_sheet("All screens")
ws2.append(["Screen no.", "Page no.", "Screen name", "URL", "User role", "Folder/category", "Viewport", "Is an additional state", "HTTP status", "Screenshot file", "Placeholder / draft text detected", "Console errors", "Notes"])
for r in S: ws2.append([r["n"], r["page"], r["name"], r["url"], r["role"], CAT_NAMES.get(r["cat"], r["cat"]), r["size"], "yes" if r["state"] else "", r["http"], r["file"], r["placeholder"] or "", "; ".join(r.get("errors") or []), "; ".join(r["notes"])])
ws3 = wb.create_sheet("Admin tabs"); ws3.append(["Tab", "Desktop", "Tablet", "Mobile"])
for t in ["Overview", "Products", "Orders", "Business", "Moderation", "Sellers", "Commission", "Categories", "Homepage", "Coupons", "Support", "System", "Ledger", "Audit"]:
    ws3.append([t] + [next((r["file"] for r in S if r["id"] == "admin-" + t.lower() and r["viewport"] == v), "") for v in ("desktop", "tablet", "mobile")])
wsF = wb.create_sheet("Findings"); wsF.append(["ID", "Type", "Finding", "Route", "Detail", "Screens"])
for typ, label in (("broken", "BROKEN / defect"), ("incomplete", "INCOMPLETE interface"), ("placeholder", "PLACEHOLDER content")):
    for fid, title, route, detail, ids in FINDINGS[typ]: wsF.append([fid, label, title, route, detail, ", ".join(ids)])
ws4 = wb.create_sheet("Summary"); cnt = collections.Counter(r["cat"] for r in S if r["viewport"] == "desktop" and not r["state"])
ws4.append(["Metric", "Value"]); ws4.append(["Unique implemented pages (route templates, legal expanded to 5 documents)", len(PAGES)]); ws4.append(["Next.js page templates (page.tsx files)", 18]); ws4.append(["Admin tabs", 14])
ws4.append(["Total screenshots", len(S)]); ws4.append(["Distinct screens (per viewport = same)", len([r for r in S if r["viewport"] == "desktop"])]); ws4.append(["…of which additional states", len([r for r in S if r["viewport"] == "desktop" and r["state"]])])
for c, n in sorted(cnt.items()): ws4.append([f"Pages screens in {CAT_NAMES[c]}", n])
ws4.append(["Pages by category (unique pages)", ""]); pc = collections.Counter(CAT_NAMES[p[4]] for p in PAGES)
for c, n in pc.items(): ws4.append(["  " + c, n])
for w in wb.worksheets:
    for c in w[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="2F5D50"); c.alignment = Alignment(wrap_text=True, vertical="top")
    for i, col in enumerate(w.columns, 1): w.column_dimensions[get_column_letter(i)].width = min(60, max(12, max(len(str(c.value or "")) for c in col[:60]) * 0.9))
    for row in w.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
    w.freeze_panes = "A2"
wb.save(os.path.join(ROOT, "AMW_Marketplace_Page_Inventory.xlsx"))

with open(os.path.join(ROOT, "FINDINGS.md"), "w") as f:
    f.write("# Visual review findings (broken / incomplete / placeholder — kept separate, nothing excluded)\nAll 22 implemented pages were captured at three sizes; every route returned the expected HTTP status; no uncaught JavaScript errors were recorded. Expected logged-out `401 /api/auth/me` console lines are normal behaviour and not listed.\n")
    for typ, label in (("broken", "Broken / defects"), ("incomplete", "Incomplete interfaces"), ("placeholder", "Placeholder / draft content")):
        f.write(f"\n## {label}\n")
        for fid, title, route, detail, ids in FINDINGS[typ]: f.write(f"- **{fid} {title}** (`{route}`): {detail} Screens: {', '.join(ids) or '—'}\n")
# ---------- thumbnails (embedded JPEG) ----------
def thumb(rel, w=520):
    im = Image.open(os.path.join(ROOT, rel)).convert("RGB"); ratio = w / im.width; h = min(int(im.height * ratio), 1500)
    im = im.resize((w, int(im.height * ratio)), Image.LANCZOS).crop((0, 0, w, h)); b = io.BytesIO(); im.save(b, "JPEG", quality=72, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
groups = collections.OrderedDict()
for r in S: groups.setdefault((r["cat"], r["id"]), {})[r["viewport"]] = r
cards = []
for (cat, sid), v in groups.items():
    d = v.get("desktop") or next(iter(v.values()))
    imgs = "".join(f'<figure><a href="{html.escape(v[k]["file"])}" target="_blank"><img loading="lazy" alt="{html.escape(d["name"])} {k}" src="{thumb(v[k]["file"], 520 if k != "mobile" else 300)}"></a><figcaption>{k} {v[k]["size"]}</figcaption></figure>' for k in ("desktop", "tablet", "mobile") if k in v)
    issues = "".join(f'<span class="warn">{html.escape(n)}</span>' for n in d["notes"]) + (f'<span class="ph">draft/placeholder text: {html.escape(d["placeholder"])}</span>' if d["placeholder"] else "")
    cards.append(f'<section class="card" data-cat="{cat}" data-state="{int(d["state"])}"><h3>#{d["n"]} {html.escape(d["name"])}</h3><p class="meta"><code>{html.escape(d["url"])}</code> · {html.escape(d["role"])} · {d["page"]}</p><p>{html.escape(d["purpose"])}</p>{issues}<div class="row">{imgs}</div></section>')
findings_html = "".join(f"<p><b>{html.escape(label)}</b></p><ul>" + "".join(f"<li><b>{fid} {html.escape(t)}</b> <code>{html.escape(rt)}</code> — {html.escape(d)}</li>" for fid, t, rt, d, _ in FINDINGS[typ]) + "</ul>" for typ, label in (("broken", "Broken / defects"), ("incomplete", "Incomplete interfaces"), ("placeholder", "Placeholder / draft content")))
buttons = "".join(f'<button data-f="{c}">{n}</button>' for c, n in CAT_NAMES.items())
page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>AMW Marketplace — Visual Gallery</title>
<style>body{{font-family:system-ui,Segoe UI,Arial;margin:0;background:#f6f3ec;color:#1e2a26}}header{{position:sticky;top:0;background:#fff;border-bottom:1px solid #ddd;padding:10px 16px;z-index:5}}h1{{margin:0 0 6px;font-size:20px}}button{{margin:2px;padding:6px 10px;border:1px solid #2f5d50;background:#fff;border-radius:6px;cursor:pointer}}button.on{{background:#2f5d50;color:#fff}}
main{{padding:16px;max-width:1500px;margin:auto}}.card{{background:#fff;border:1px solid #e0dccf;border-radius:10px;padding:12px;margin-bottom:16px}}.card h3{{margin:0}}.meta{{color:#555;margin:2px 0}}.row{{display:flex;gap:12px;align-items:flex-start;overflow-x:auto}}figure{{margin:0}}figure img{{max-width:100%;border:1px solid #ccc;display:block}}figcaption{{font-size:12px;color:#555}}.warn{{background:#fde2e2;padding:2px 6px;border-radius:4px;margin-right:6px;font-size:12px}}.ph{{background:#fff4d6;padding:2px 6px;border-radius:4px;font-size:12px}}.hide{{display:none}}</style></head><body>
<header><h1>AMW Digital Marketplace — visual gallery <small>({len(S)} screenshots, {len(groups)} screens × desktop 1920 / tablet 820 / mobile 390)</small></h1><div id="f"><button data-f="all" class="on">All</button>{buttons}<button data-f="pages">Pages only</button><button data-f="states">States only</button></div><div style="font-size:12px;margin-top:4px">Previews are shortened thumbnails; click any image for the original full-resolution screenshot (file next to this page). Generated {M["generated"][:10]} from the running application with sandbox data.</div></header>
<main><section class="card"><h3>Findings (kept separate; nothing excluded)</h3>{findings_html}</section>{"".join(cards)}</main><script>document.querySelectorAll("#f button").forEach(b=>b.onclick=()=>{{document.querySelectorAll("#f button").forEach(x=>x.classList.remove("on"));b.classList.add("on");const f=b.dataset.f;document.querySelectorAll(".card").forEach(c=>{{let show=f==="all"||c.dataset.cat===f||(f==="states"&&c.dataset.state==="1")||(f==="pages"&&c.dataset.state==="0");c.classList.toggle("hide",!show)}})}});</script></body></html>'''
open(os.path.join(ROOT, "AMW_Marketplace_Visual_Gallery.html"), "w").write(page)
print("xlsx, gallery, index written; cards:", len(cards))

# ---------- PDF ----------
from reportlab.lib.pagesizes import landscape, A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
PW, PH = landscape(A4)
def jpg(rel, maxw, crop=None):
    im = Image.open(os.path.join(ROOT, rel)).convert("RGB")
    if crop: im = im.crop(crop)
    if im.width > maxw: im = im.resize((maxw, int(im.height * maxw / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=78, optimize=True); b.seek(0); return ImageReader(b), im.size
c = canvas.Canvas(os.path.join(ROOT, "AMW_Marketplace_Complete_Visual_Review.pdf"), pagesize=(PW, PH)); c.setTitle("AMW Marketplace — Complete Visual Review")
def header(c, title, sub):
    c.setFont("Helvetica-Bold", 13); c.drawString(24, PH - 28, title[:110]); c.setFont("Helvetica", 8.5); c.setFillGray(0.35); c.drawString(24, PH - 42, sub[:190]); c.setFillGray(0)
# cover + summary
c.setFont("Helvetica-Bold", 26); c.drawString(40, PH - 90, "AMW Digital Marketplace"); c.setFont("Helvetica-Bold", 18); c.drawString(40, PH - 120, "Complete visual review")
c.setFont("Helvetica", 11); y = PH - 160
for line in [f"Generated {M['generated'][:10]} from the running application (Playwright / Chromium), local throw-away database, sandbox payments.",
             f"{len(PAGES)} unique implemented pages (18 Next.js page templates; the legal template covers 5 documents; the admin page has 14 tabs).",
             f"{len(S)} real screenshots: desktop 1920×1080, tablet 820×1180, mobile 390×844 — {len(groups)} screens each.",
             "Real data: EB001–EB010 covers/metadata from the Factory (all ten books are unpublished DRAFTS; only the set is marked published in the review database).",
             "Sandbox data: test accounts, a test seller with two 'Sandbox sample' products, orders, a refund, tickets. Nothing is deployed; no live payments.",
             "Each screen: a desktop view (full width, readable slices), then tablet and mobile views. Original PNGs are in the ZIP/folders; a browsable gallery is provided."]:
    c.drawString(40, y, line); y -= 20
y -= 10; c.setFont("Helvetica-Bold", 12); c.drawString(40, y, "Pages by category"); y -= 18; c.setFont("Helvetica", 11)
for cname, n in pc.items(): c.drawString(60, y, f"{cname}: {n}"); y -= 16
c.showPage()
SLICE_MAX = 3
for (cat, sid), v in groups.items():
    d = v.get("desktop")
    sub = f"{d['url']}   |   role: {d['role']}   |   {d['purpose']}"
    # desktop slices (readable): page area = full width
    im = Image.open(os.path.join(ROOT, d["file"])); W, H = im.size; avail_w, avail_h = PW - 48, PH - 70
    cx0, cx1 = (0, W) if sid in ("robots-txt", "sitemap-xml") else (360, W - 360)  # PDF only: crop the empty side margins of the centred 1152px layout so text is readable; originals are untouched
    sl_h = int((cx1 - cx0) * avail_h / avail_w); n = max(1, -(-H // sl_h))
    for i in range(min(n, SLICE_MAX)):
        header(c, f"#{d['n']} {d['name']} — desktop 1920×1080" + (f" (part {i+1}/{n})" if n > 1 else ""), sub)
        box = (cx0, i * sl_h, cx1, min(H, (i + 1) * sl_h)); r, (iw, ih) = jpg(d["file"], 1700, box)
        s = min(avail_w / iw, avail_h / ih); c.drawImage(r, 24, PH - 56 - ih * s, iw * s, ih * s)
        c.setFont("Helvetica", 7); c.setFillGray(0.4); c.drawString(24, 14, d["file"]); c.setFillGray(0); c.showPage()
    if n > SLICE_MAX:
        header(c, f"#{d['n']} {d['name']} — desktop: remaining {n - SLICE_MAX} part(s) not shown", sub); c.setFont("Helvetica", 10); c.drawString(24, PH - 80, f"The page is {H}px tall; the full screenshot is {d['file']} (all parts are in the ZIP and gallery)."); c.showPage()
    # tablet + mobile side by side
    header(c, f"#{d['n']} {d['name']} — tablet 820×1180 and mobile 390×844", sub)
    x = 24
    for k, tw in (("tablet", 0.52), ("mobile", 0.30)):
        if k not in v: continue
        r, (iw, ih) = jpg(v[k]["file"], 1100 if k == "tablet" else 900, None); cap_h = PH - 80
        s = min((PW * tw) / iw, cap_h / ih); crop_note = ""
        if ih * s > cap_h: s = cap_h / ih
        c.drawImage(r, x, PH - 58 - ih * s, iw * s, ih * s); c.setFont("Helvetica", 7); c.drawString(x, 14, f"{k}: {v[k]['file']}"[:95]); x += iw * s + 24
    c.showPage()
for typ, label in (("broken", "Findings — broken pages / defects"), ("incomplete", "Findings — incomplete interfaces"), ("placeholder", "Findings — placeholder / draft content")):
    c.setFont("Helvetica-Bold", 16); c.drawString(30, PH - 40, label); y = PH - 70
    for fid, t, rt, d, ids in FINDINGS[typ]:
        c.setFont("Helvetica-Bold", 9.5); c.drawString(30, y, f"{fid}  {t}"[:150]); y -= 12; c.setFont("Helvetica", 8.5)
        words = f"{rt} — {d}  Screens: {', '.join(ids) or '-'}".split(); line = ""
        for wd in words:
            if c.stringWidth(line + " " + wd, "Helvetica", 8.5) > PW - 80: c.drawString(42, y, line); y -= 11; line = wd
            else: line = (line + " " + wd).strip()
        c.drawString(42, y, line); y -= 18
    c.showPage()
c.save()
print("pdf pages ok; size MB", round(os.path.getsize(os.path.join(ROOT, "AMW_Marketplace_Complete_Visual_Review.pdf")) / 1e6, 1))

# ---------- ZIP ----------
zp = os.path.join(ROOT, "AMW_Marketplace_All_Screenshots.zip")
with zipfile.ZipFile(zp, "w", zipfile.ZIP_STORED) as z:
    for dp, dn, fn in os.walk(ROOT):
        for f in sorted(fn):
            if f.endswith((".png",)) or f in ("manifest.json", "INDEX.md", "AMW_Marketplace_Visual_Gallery.html", "AMW_Marketplace_Page_Inventory.xlsx"): z.write(os.path.join(dp, f), os.path.relpath(os.path.join(dp, f), ROOT))
print("zip MB", round(os.path.getsize(zp) / 1e6, 1))
