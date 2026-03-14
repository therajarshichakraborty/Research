from papertrail.bib import load_bibtex, paper_to_bibtex, parse_fields

SAMPLE = """
@inproceedings{vaswani2017attention,
  title = {Attention Is All You Need},
  author = {Vaswani, Ashish and Shazeer, Noam and Parmar, Niki},
  booktitle = {Advances in Neural Information Processing Systems},
  year = {2017}
}

@article{he2016deep,
  title = "Deep Residual Learning for {Image} Recognition",
  author = "He, Kaiming and Zhang, Xiangyu",
  year = 2016,
}
"""


def test_parses_two_entries():
    papers = load_bibtex(SAMPLE)
    assert [p.key for p in papers] == ["vaswani2017attention", "he2016deep"]


def test_fields_and_authors():
    first, second = load_bibtex(SAMPLE)
    assert first.authors == ["Vaswani, Ashish", "Shazeer, Noam", "Parmar, Niki"]
    assert first.venue.startswith("Advances")
    assert second.year == 2016
    assert second.title == "Deep Residual Learning for Image Recognition"


def test_nested_braces_are_flattened():
    fields = parse_fields(" title = {A {B} C},\n")
    assert fields["title"] == "A B C"


def test_round_trip():
    paper = load_bibtex(SAMPLE)[0]
    again = load_bibtex(paper_to_bibtex(paper))[0]
    assert again == paper


def test_ignores_comment_blocks():
    text = "@comment{generated, by zotero}\n" + SAMPLE
    assert len(load_bibtex(text)) == 2


def test_misc_entries_use_howpublished():
    text = "@misc{radford2019language,\n  title = {GPT-2},\n  howpublished = {OpenAI blog},\n  year = {2019}\n}"
    assert load_bibtex(text)[0].venue == "OpenAI blog"


def test_latex_accents_are_decoded():
    fields = parse_fields(" author = {Schmidhuber, J{\\\"u}rgen and Ram{\\'o}n, Jos{\\'e}},\n")
    assert fields["author"] == "Schmidhuber, Jürgen and Ramón, José"
