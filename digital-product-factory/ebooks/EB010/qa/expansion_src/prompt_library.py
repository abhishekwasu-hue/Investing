"""EB010-only copy of the prompt-library step of tools/business_extras.py (that script loops over all books, so it is not run here).
usage (from factory root): python3 ebooks/EB010/qa/expansion_src/prompt_library.py"""
import glob, os, re
b = "EB010"; fin = f"ebooks/{b}/v2/final"
out = [f"# {b} V2 Prompt Library (extracted from the book)\n\nEvery prompt was copied from the book. None has been run against a live AI service in this environment. Record your own test results. Before pasting any prompt, follow its input-safety line.\n"]
n = 0
for f in sorted(glob.glob(f"ebooks/{b}/manuscript/*.md")):
    for m in re.finditer(r"```\n(.*?)```", open(f).read(), re.S):
        body = m.group(1).strip()
        if re.search(r"\[(paste|describe|enter|list)|Policy:|Enquiry:|Rate card:|Synthetic", body) or len(body) > 80:
            n += 1
            out.append(f"## Prompt {n} (source: {os.path.basename(f)})\n\n```\n{body}\n```\n\nStatus: UNTESTED in this environment.\n")
open(f"{fin}/{b}_V2_Prompt_Library.md", "w").write("\n".join(out)); print("prompts", n)
