"""Writes the new EB010 chapters (11-24) into ../../manuscript from computed tables. Run: python3 gen.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import gen_a, gen_b, gen_c, gen_d, gen_e
OUT = pathlib.Path(__file__).resolve().parents[2] / "manuscript"
FILES = {11:("where-ai-helps-and-where-it-should-not",gen_a.ch11),12:("whatsapp-quotation-to-payment",gen_a.ch12),
 13:("customer-replies-in-three-languages",gen_b.ch13),14:("upi-collection-and-reconciliation-worked",gen_b.ch14),
 15:("credit-control-and-vendor-follow-up",gen_b.ch15),16:("document-intake-and-invoice-data",gen_c.ch16),
 17:("tool-scorecard-and-vendor-due-diligence",gen_c.ch17),18:("designing-a-pilot",gen_d.ch18),
 19:("rupee-cost-and-benefit-worksheet",gen_d.ch19),20:("safe-use-rules-and-incident-plan",gen_d.ch20),
 21:("staff-training-and-shift-handover",gen_d.ch21),22:("scenarios-shop-and-wholesaler",gen_e.ch22),
 23:("scenarios-manufacturer-and-service",gen_e.ch23),24:("exercises-with-answer-keys",gen_e.ch24)}
if __name__ == "__main__":
    tot = 0
    for n,(slug,fn) in FILES.items():
        t = fn(); (OUT/f"ch{n}-{slug}.md").write_text(t); w=len(t.split()); tot+=w; print(n,slug,w)
    print("total words", tot)
