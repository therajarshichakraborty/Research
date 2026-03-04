from papertrail.models import Paper
from papertrail.store import Store


def make(title, year=2020, tags=()):
    return Paper(title=title, authors=["Jane Doe"], year=year, tags=list(tags))


def test_round_trip(tmp_path):
    path = tmp_path / "lib.json"
    store = Store(path)
    store.add(make("Attention Is All You Need", 2017, ["nlp"]))
    store.save()
    reloaded = Store(path)
    assert len(reloaded) == 1
    assert reloaded.get("doe2017attention").tags == ["nlp"]


def test_add_rejects_existing_key(tmp_path):
    store = Store(tmp_path / "lib.json")
    assert store.add(make("Same Title"))
    assert not store.add(make("Same Title"))


def test_search_matches_all_terms(tmp_path):
    store = Store(tmp_path / "lib.json")
    store.add(make("Residual Learning"))
    store.add(make("Generative Models"))
    assert [p.title for p in store.search("residual learning")] == ["Residual Learning"]


def test_tags(tmp_path):
    store = Store(tmp_path / "lib.json")
    store.add(make("A paper", tags=["vision"]))
    store.add(make("B paper", tags=["vision", "nlp"]))
    assert store.all_tags() == {"nlp": 1, "vision": 2}
    assert len(store.with_tag("vision")) == 2


def test_duplicate_detected_by_title(tmp_path):
    store = Store(tmp_path / "lib.json")
    store.add(make("Attention Is All You Need"))
    dup = Paper(title="Attention is all you need!", authors=["A. Vaswani"], year=2017)
    assert store.find_duplicate(dup) is not None
    assert not store.add(dup)


def test_rename(tmp_path):
    store = Store(tmp_path / "lib.json")
    store.add(make("Residual Learning"))
    assert store.rename("doe2020residual", "he2016deep")
    assert store.get("he2016deep").key == "he2016deep"
    assert not store.rename("missing", "x")
