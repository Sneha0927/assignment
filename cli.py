import argparse
from pubmed_fetcher.api import fetch_pubmed_ids, fetch_pubmed_details
from pubmed_fetcher.utils import save_to_csv
import pprint

def main():
    parser = argparse.ArgumentParser(description="Fetch PubMed papers with non-academic authors")
    parser.add_argument("query", help="Query to search PubMed")
    parser.add_argument("-f", "--file", help="Filename to save CSV output")
    parser.add_argument("-d", "--debug", action="store_true", help="Print debug output")
    args = parser.parse_args()

    ids = fetch_pubmed_ids(args.query)
    details = fetch_pubmed_details(ids)

    if args.debug:
        pprint.pprint(details)

    if args.file:
        save_to_csv(details, args.file)
    else:
        pprint.pprint(details)

if __name__ == "__main__":
    main()