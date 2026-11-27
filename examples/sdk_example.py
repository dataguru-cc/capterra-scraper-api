"""Capterra scraper API: DataGuru Python SDK example.

Runs DataGuru's Capterra APIs and prints the JSON they return:
  - Capterra Software Details: $0.0022 per successful request ($2.20 per 1,000)
  - Capterra Software Search: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py capterra-software-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def capterra_software_details(dg):
    """Capterra Software Details: Get a software product's Capterra profile from its URL, including ratings and rating breakdown, review sentiment, pricing plans, pros and cons, features, integrations, alternatives, support and deployment options, reviewer demographics, FAQs and recent reviews."""
    return dg.call(
        "capterra-software-details",
        product_url="https://www.capterra.com/p/61368/Salesforce/",
    )


def capterra_software_search(dg):
    """Capterra Software Search: Search Capterra by keyword or category URL and get the ranked software in the best matching category with ratings, review counts, rating breakdowns, vendors, descriptions, pricing and free trial flags, and related categories."""
    return dg.call(
        "capterra-software-search",
        query="https://www.capterra.com/project-management-software/",
    )


EXAMPLES = {
    "capterra-software-details": capterra_software_details,
    "capterra-software-search": capterra_software_search,
}
DEFAULT = ['capterra-software-details', 'capterra-software-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
