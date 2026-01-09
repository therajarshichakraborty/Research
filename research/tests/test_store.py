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
