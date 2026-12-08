"""Writes the new EB009 chapters (11-22) and Appendix C into ../../manuscript from computed tables. Run: python3 -I gen.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import gen_a, gen_b, gen_c, gen_d
OUT = pathlib.Path(__file__).resolve().parents[2] / "manuscript"
FILES = {11:("choosing-what-to-automate",gen_a.ch11),12:("mapping-the-process",gen_a.ch12),13:("trigger-and-action-patterns",gen_a.ch13),
 14:("validation-rules-in-practice",gen_a.ch14),15:("errors-retries-and-alerts",gen_b.ch15),16:("test-plans",gen_b.ch16),
 17:("permissions-secrets-and-data-hygiene",gen_b.ch17),18:("rollback-kill-switches-and-logs",gen_b.ch18),
 19:("monitoring-and-the-weekly-review",gen_c.ch19),20:("cost-time-saved-and-payback",gen_c.ch20),21:("four-worked-designs",gen_c.ch21),
 22:("exercises-with-answer-keys",gen_d.ch22)}
if __name__ == "__main__":
    tot = 0
    for n,(slug,fn) in FILES.items():
        t = fn(); (OUT/f"ch{n}-{slug}.md").write_text(t); w=len(t.split()); tot+=w; print(n,slug,w)
    t = gen_d.apC(); (OUT/"ap-C-templates.md").write_text(t); tot += len(t.split()); print("ap-C", len(t.split()))
    print("total words", tot)
