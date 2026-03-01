from papertrail.arxiv import parse_arxiv_id


def test_parses_ids_and_urls():
    assert parse_arxiv_id("1706.03762") == "1706.03762"
    assert parse_arxiv_id("https://arxiv.org/abs/2106.09685v2") == "2106.09685"
    assert parse_arxiv_id("arXiv:2305.14314") == "2305.14314"
    assert parse_arxiv_id("https://arxiv.org/pdf/hep-th/9901001") == "hep-th/9901001"


def test_rejects_garbage():
    assert parse_arxiv_id("not an id") is None
