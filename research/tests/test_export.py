from papertrail.export import to_markdown
from papertrail.models import Paper


def test_markdown_lists_papers_with_status():
    papers = [
        Paper(title="Attention Is All You Need", authors=["Ashish Vaswani"], year=2017, status="done"),
        Paper(title="Deep Residual Learning", authors=["Kaiming He"], year=2016),
    ]
    text = to_markdown(papers)
    assert "- [x] **Attention Is All You Need** (2017)" in text
    assert "- [ ] **Deep Residual Learning** (2016)" in text
    assert "_2 papers_" in text


def test_markdown_groups_by_tag():
    papers = [Paper(title="ViT", authors=["A. Dosovitskiy"], year=2020, tags=["vision"])]
    text = to_markdown(papers, by_tag=True)
    assert "## vision" in text


def test_bibtex_export_round_trips():
    from papertrail.bib import load_bibtex
    from papertrail.export import to_bibtex

    papers = [Paper(title="LoRA", authors=["Hu, Edward J."], year=2022, venue="ICLR")]
    assert load_bibtex(to_bibtex(papers)) == papers


def test_json_export():
    import json

    from papertrail.export import to_json

    data = json.loads(to_json([Paper(title="ViT", authors=["A"], year=2021)]))
    assert data[0]["key"] == "a2021vit"


def test_csv_export_has_header_and_rows():
    from papertrail.export import to_csv

    rows = to_csv([Paper(title="Adam, revisited", authors=["D. Kingma", "J. Ba"], year=2015)]).splitlines()
    assert rows[0].startswith("key,title,authors")
    assert '"Adam, revisited"' in rows[1]


def test_markdown_export_of_fixture_library(sample_papers):
    text = to_markdown(sample_papers, by_tag=True)
    assert text.count("## ") == 3
    assert "[~] **LoRA**" in text
