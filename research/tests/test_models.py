from papertrail.models import Paper, make_key


def test_make_key_uses_surname_year_and_first_word():
    assert make_key(["Ashish Vaswani"], 2017, "Attention Is All You Need") == "vaswani2017attention"


def test_make_key_handles_last_first_format():
    assert make_key(["He, Kaiming"], 2016, "Deep Residual Learning") == "he2016deep"


def test_make_key_skips_stopwords():
    assert make_key(["Ian Goodfellow"], 2014, "The Generative Adversarial Nets") == "goodfellow2014generative"


def test_make_key_without_authors():
    assert make_key([], None, "") == "anonuntitled"


def test_paper_round_trip():
    p = Paper(title="Adam", authors=["Diederik Kingma"], year=2014)
    assert Paper.from_dict(p.to_dict()) == p
