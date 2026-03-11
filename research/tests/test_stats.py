from papertrail.models import Paper
from papertrail.stats import format_summary, summarise


def test_summary_counts():
    papers = [
        Paper(title="A", authors=["X"], year=2017, status="done", added="2026-01-03", tags=["nlp"]),
        Paper(title="B", authors=["Y"], year=2020, added="2026-02-10", tags=["nlp", "vision"]),
    ]
    s = summarise(papers)
    assert s["total"] == 2
    assert s["status"] == {"done": 1, "to-read": 1}
    assert s["added_per_month"] == {"2026-01": 1, "2026-02": 1}
    assert s["top_tags"][0] == ("nlp", 2)
    assert "publication years: 2017-2020" in format_summary(s)


def test_empty_library():
    assert format_summary(summarise([])).startswith("papers: 0")


def test_longest_streak():
    from papertrail.stats import longest_streak

    assert longest_streak(["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-07", ""]) == 3
    assert longest_streak([]) == 0
