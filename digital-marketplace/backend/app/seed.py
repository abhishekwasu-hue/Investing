"""Idempotent seed of roles, permissions and the category taxonomy (data, editable from admin; no products)."""
from sqlalchemy.orm import Session

from . import models as m
from .permissions import PERMISSIONS, ROLE_PERMS, ROLES

# (slug, en, hi, mr, formats)
CATEGORIES = [
    ("ebooks", "E-books", "ई-बुक्स", "ई-पुस्तके", ["pdf", "epub"]),
    ("childrens-storybooks", "Children's Storybooks", "बच्चों की कहानी की किताबें", "मुलांची गोष्टीची पुस्तके", ["pdf", "epub"]),
    ("educational-resources", "Educational Resources", "शैक्षिक संसाधन", "शैक्षणिक साहित्य", ["pdf", "docx", "zip"]),
    ("printables", "Printables", "प्रिंटेबल्स", "प्रिंटेबल्स", ["pdf", "png"]),
    ("digital-planners", "Digital Planners", "डिजिटल प्लानर", "डिजिटल प्लॅनर", ["pdf"]),
    ("digital-wall-art", "Digital Wall Art", "डिजिटल वॉल आर्ट", "डिजिटल वॉल आर्ट", ["png", "jpg", "pdf"]),
    ("business-templates", "Business Templates", "बिज़नेस टेम्पलेट", "व्यवसाय टेम्पलेट", ["docx", "xlsx", "pdf"]),
    ("spreadsheet-templates", "Excel & Spreadsheet Templates", "एक्सेल टेम्पलेट", "एक्सेल टेम्पलेट", ["xlsx", "csv"]),
    ("financial-calculators", "Financial Calculators", "वित्तीय कैलकुलेटर", "आर्थिक कॅल्क्युलेटर", ["xlsx"]),
    ("trading-education", "Trading Educational Resources", "ट्रेडिंग शिक्षा", "ट्रेडिंग शिक्षण", ["pdf", "xlsx"]),
    ("canva-templates", "Canva Templates", "कैनवा टेम्पलेट", "कॅनव्हा टेम्पलेट", ["pdf", "txt"]),
    ("wedding-invitations", "Wedding Invitations", "शादी के निमंत्रण", "लग्नपत्रिका", ["pdf", "png"]),
    ("graphics-illustrations", "Graphics & Illustrations", "ग्राफिक्स", "ग्राफिक्स", ["png", "zip"]),
    ("fonts-typography", "Fonts & Typography", "फ़ॉन्ट", "फॉन्ट", ["ttf", "otf", "zip"]),
    ("software-apps", "Software & Applications", "सॉफ़्टवेयर", "सॉफ्टवेअर", ["zip"]),
    ("ai-prompts-workflows", "AI Prompts & Workflows", "एआई प्रॉम्प्ट", "एआय प्रॉम्प्ट", ["pdf", "txt", "json"]),
    ("video-assets", "Video Assets", "वीडियो एसेट्स", "व्हिडिओ", ["mp4", "zip"]),
    ("audio-assets", "Audio Assets", "ऑडियो एसेट्स", "ऑडिओ", ["mp3", "zip"]),
    ("stock-photography", "Stock Photography", "स्टॉक फ़ोटोग्राफ़ी", "स्टॉक फोटो", ["jpg", "png"]),
    ("online-courses", "Online Courses", "ऑनलाइन कोर्स", "ऑनलाइन कोर्स", ["zip", "mp4", "pdf"]),
    ("agricultural-resources", "Agricultural Resources", "कृषि संसाधन", "कृषी साहित्य", ["pdf", "xlsx"]),
    ("productivity-templates", "Productivity Templates", "उत्पादकता टेम्पलेट", "उत्पादकता टेम्पलेट", ["xlsx", "pdf", "docx"]),
    ("digital-bundles", "Digital Bundles", "डिजिटल बंडल", "डिजिटल बंडल", ["zip"]),
    ("website-templates", "Website Templates & UI Kits", "वेबसाइट टेम्पलेट", "वेबसाइट टेम्पलेट", ["zip"]),
    ("regional-language", "Regional Language Products", "क्षेत्रीय भाषा", "प्रादेशिक भाषा", ["pdf", "epub"]),
]
COMMON_ATTRS = [("page_count", "Page count", "number", False), ("software", "Software compatibility", "text", False)]


def seed_core(db: Session) -> None:
    for name, priv in ROLES.items():
        if not db.get(m.Role, name):
            db.add(m.Role(name=name, is_privileged=priv))
    for p in PERMISSIONS:
        if not db.get(m.Permission, p):
            db.add(m.Permission(code=p))
    db.flush()
    for role, perms in ROLE_PERMS.items():
        for p in perms:
            if not db.get(m.RolePermission, (role, p)):
                db.add(m.RolePermission(role=role, permission=p))
    db.commit()


def seed_categories(db: Session) -> int:
    n = 0
    for i, (slug, en, hi, mr, fmts) in enumerate(CATEGORIES):
        if db.query(m.Category).filter_by(slug=slug).first():
            continue
        c = m.Category(slug=slug, names={"en": en, "hi": hi, "mr": mr}, supported_formats=fmts, sort_order=i)
        c.attributes = [m.CategoryAttribute(key=k, labels={"en": lbl}, type=t, required=r, filterable=(k == "software"))
                        for k, lbl, t, r in COMMON_ATTRS]
        db.add(c)
        n += 1
    db.commit()
    return n
