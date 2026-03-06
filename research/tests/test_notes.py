from papertrail.models import Paper
from papertrail.notes import ensure_note


def test_creates_note_once(tmp_path):
    paper = Paper(title="Layer Normalization", authors=["Jimmy Ba"], year=2016)
    path = ensure_note(tmp_path, paper)
    assert path.name == "ba2016layer.md"
    assert "# Layer Normalization" in path.read_text(encoding="utf-8")
    path.write_text("my notes", encoding="utf-8")
    ensure_note(tmp_path, paper)
    assert path.read_text(encoding="utf-8") == "my notes"


def test_search_notes(tmp_path):
    from papertrail.notes import search_notes

    (tmp_path / "a.md").write_text("Residual connections\nhelp deep nets\n", encoding="utf-8")
    (tmp_path / "b.md").write_text("nothing here\n", encoding="utf-8")
    hits = search_notes(tmp_path, "DEEP")
    assert [(p.name, n) for p, n, _ in hits] == [("a.md", 2)]
