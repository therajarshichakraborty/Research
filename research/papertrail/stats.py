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
        "streak": longest_streak(p.added for p in papers),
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
    if s.get("streak"):
        lines.append(f"longest streak: {s['streak']} day(s)")
    if s["oldest"]:
        lines.append(f"publication years: {s['oldest']}-{s['newest']}")
    return "\n".join(lines)


def longest_streak(dates: Iterable[str]) -> int:
    """Longest run of consecutive days on which at least one paper was added."""
    from datetime import date, timedelta

    days = sorted({date.fromisoformat(d[:10]) for d in dates if d})
    best = run = 0
    prev = None
    for day in days:
        run = run + 1 if prev and day - prev == timedelta(days=1) else 1
        best = max(best, run)
        prev = day
    return best
