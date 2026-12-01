"""AI module. Deterministic, non-LLM helpers work out of the box; LLM providers plug in via AIProvider.
Every output is a SUGGESTION requiring human approval; legal/copyright/financial output is never authoritative."""
import re
from collections import Counter
from difflib import SequenceMatcher
from typing import Protocol

STOP = set("the a an and or of to in for on with your you is are this that from by as at it be how what".split())
RISK_TERMS = ["disney", "marvel", "pokemon", "nike", "coca-cola", "harry potter", "taylor swift", "official", "licensed by", "trademark", "©"]


class AIProvider(Protocol):
    name: str

    def complete(self, prompt: str, max_tokens: int) -> tuple[str, int]: ...  # (text, cost_micro_usd)


def suggest_keywords(title: str, description: str, n: int = 10) -> list[str]:
    words = [w for w in re.findall(r"[a-zA-Zऀ-ॿ]{3,}", f"{title} {title} {description}".lower()) if w not in STOP]
    return [w for w, _ in Counter(words).most_common(n)]


def classify_category(text: str, categories: list[tuple[str, dict, list[str]]]) -> list[dict]:
    """categories: (slug, names, []) -> ranked by token overlap with the category name. Suggestion only."""
    toks = set(re.findall(r"[a-z]{3,}", text.lower())) - STOP
    scored = []
    for slug, names, _ in categories:
        ct = set(re.findall(r"[a-z]{3,}", (names.get("en", "") + " " + slug.replace("-", " ")).lower())) - STOP
        s = len(toks & ct)
        if s:
            scored.append({"slug": slug, "score": s})
    return sorted(scored, key=lambda x: -x["score"])[:3]


def similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


def duplicate_candidates(title: str, description: str, others: list[tuple[int, str, str]], threshold: float = 0.8) -> list[dict]:
    out = []
    for pid, t, d in others:
        s = max(similarity(title, t), similarity(description[:400], d[:400]) if description and d else 0)
        if s >= threshold:
            out.append({"product_id": pid, "similarity": round(s, 3)})
    return sorted(out, key=lambda x: -x["similarity"])


def copyright_risk_flags(text: str) -> list[str]:
    t = text.lower()
    return [f"mentions '{x}'" for x in RISK_TERMS if x in t]


def quality_checks(title: str, description: str, has_cover: bool, n_files: int) -> list[str]:
    issues = []
    if len(title) < 10:
        issues.append("title is very short")
    if len(description.split()) < 40:
        issues.append("description is under 40 words")
    if not has_cover:
        issues.append("no cover image")
    if n_files == 0:
        issues.append("no product files")
    return issues
