from papertrail.cli import main

BIB = """@article{he2016deep,
  title = {Deep Residual Learning for Image Recognition},
  author = {He, Kaiming and Zhang, Xiangyu},
  year = {2016}
}
"""


def run(lib, *args):
    return main(["--library", str(lib), *args])


def test_add_status_and_list(tmp_path, capsys):
    bib = tmp_path / "refs.bib"
    bib.write_text(BIB, encoding="utf-8")
    lib = tmp_path / "lib.json"
    assert run(lib, "add", str(bib), "-t", "vision") == 0
    assert run(lib, "status", "he2016deep", "done") == 0
    capsys.readouterr()
    run(lib, "list")
    assert "[x] he2016deep" in capsys.readouterr().out


def test_unknown_key_is_an_error(tmp_path):
    assert run(tmp_path / "lib.json", "tag", "missing2020paper", "nlp") == 1


def test_list_filters_and_tags(tmp_path, capsys):
    bib = tmp_path / "refs.bib"
    bib.write_text(BIB, encoding="utf-8")
    lib = tmp_path / "lib.json"
    run(lib, "add", str(bib), "-t", "vision")
    capsys.readouterr()
    run(lib, "list", "--status", "done")
    assert "he2016deep" not in capsys.readouterr().out
    run(lib, "list", "--sort", "title")
    assert "he2016deep" in capsys.readouterr().out
    run(lib, "tags")
    assert "vision" in capsys.readouterr().out
