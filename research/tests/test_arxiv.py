from papertrail.arxiv import parse_arxiv_id


def test_parses_ids_and_urls():
    assert parse_arxiv_id("1706.03762") == "1706.03762"
    assert parse_arxiv_id("https://arxiv.org/abs/2106.09685v2") == "2106.09685"
    assert parse_arxiv_id("arXiv:2305.14314") == "2305.14314"
    assert parse_arxiv_id("https://arxiv.org/pdf/hep-th/9901001") == "hep-th/9901001"


def test_rejects_garbage():
    assert parse_arxiv_id("not an id") is None


ATOM_SAMPLE = """<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <entry>
    <id>http://arxiv.org/abs/2106.09685v2</id>
    <published>2021-06-17T17:37:18Z</published>
    <title>LoRA: Low-Rank Adaptation of
      Large Language Models</title>
    <summary>  We propose Low-Rank Adaptation.  </summary>
    <author><name>Edward J. Hu</name></author>
    <author><name>Yelong Shen</name></author>
  </entry>
</feed>
"""


def test_parse_atom():
    from papertrail.arxiv import parse_atom

    paper = parse_atom(ATOM_SAMPLE)
    assert paper.title == "LoRA: Low-Rank Adaptation of Large Language Models"
    assert paper.authors == ["Edward J. Hu", "Yelong Shen"]
    assert paper.year == 2021
    assert paper.key == "hu2021lora"
    assert paper.url.endswith("2106.09685")
