.PHONY: install test import export stats

LIB ?= data/library.json

install:
	pip install -e ".[dev]"

test:
	pytest -q

import:
	papertrail --library $(LIB) add references.bib

export:
	papertrail --library $(LIB) export --by-tag -o reading-list.md

stats:
	papertrail --library $(LIB) stats
