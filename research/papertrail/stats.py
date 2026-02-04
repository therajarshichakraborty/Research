"""Reading statistics."""
from __future__ import annotations

from collections import Counter
from typing import Iterable

from .models import Paper


def summarise(papers: Iterable[Paper]) -> dict:
    papers = list(papers)
    by_year = Counter(p.year for p in papers if p.year)
    return {
        "total": len(papers),
        "status": dict(Counter(p.status for p in papers)),
        "added_per_month": dict(sorted(Counter(p.added[:7] for p in papers if p.added).items())),
        "top_tags": Counter(t for p in papers for t in p.tags).most_common(10),
        "oldest": min(by_year) if by_year else None,
        "newest": max(by_year) if by_year else None,
    }


def format_summary(s: dict) -> str:
    lines = [f"papers: {s['total']}"]
    for status in ("to-read", "reading", "done"):
        lines.append(f"  {status:<8} {s['status'].get(status, 0)}")
    if s["added_per_month"]:
        lines.append("added per month:")
        peak = max(s["added_per_month"].values())
        for month, n in s["added_per_month"].items():
            bar = "#" * max(1, round(20 * n / peak))
            lines.append(f"  {month}  {bar} {n}")
    if s["top_tags"]:
        lines.append("top tags: " + ", ".join(f"{t} ({n})" for t, n in s["top_tags"]))
    if s["oldest"]:
        lines.append(f"publication years: {s['oldest']}-{s['newest']}")
    return "\n".join(lines)
