# PubMed Fetcher

This command-line tool fetches PubMed papers based on a search query and filters them to identify papers with non-academic authors (e.g., pharmaceutical or biotech companies).

## Features
- Accepts full PubMed query syntax.
- Outputs CSV file with author/company/email details.
- Heuristics to filter non-academic affiliations.
- Typed Python, modular code.

## Installation
```bash
git clone https://github.com/yourname/pubmed-fetcher.git
cd pubmed-fetcher
poetry install
```

## Usage
```bash
poetry run get-papers-list "cancer AND therapy" -f results.csv --debug
```

## Tools Used
- [Poetry](https://python-poetry.org/) for dependency management.
- [NCBI E-Utilities API](https://www.ncbi.nlm.nih.gov/books/NBK25499/) for PubMed queries.

## Notes
- A heuristic is used to detect non-academic institutions by checking for keywords in affiliations.
- Emails are extracted from affiliations if present.