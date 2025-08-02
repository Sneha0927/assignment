import requests
from typing import List, Dict, Optional
import xml.etree.ElementTree as ET

BASE_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"

def fetch_pubmed_ids(query: str) -> List[str]:
    url = f"{BASE_URL}esearch.fcgi"
    params = {"db": "pubmed", "term": query, "retmax": 100}
    response = requests.get(url, params=params)
    response.raise_for_status()
    root = ET.fromstring(response.content)
    return [id_elem.text for id_elem in root.findall(".//Id")]

def fetch_pubmed_details(pubmed_ids: List[str]) -> List[Dict]:
    ids = ",".join(pubmed_ids)
    url = f"{BASE_URL}efetch.fcgi"
    params = {"db": "pubmed", "id": ids, "retmode": "xml"}
    response = requests.get(url, params=params)
    response.raise_for_status()
    root = ET.fromstring(response.content)
    return parse_pubmed_xml(root)

def parse_pubmed_xml(root: ET.Element) -> List[Dict]:
    papers = []
    for article in root.findall(".//PubmedArticle"):
        pubmed_id = article.findtext(".//PMID")
        title = article.findtext(".//ArticleTitle")
        pub_date = article.findtext(".//PubDate/Year")
        authors = []
        companies = []
        email = None

        for author in article.findall(".//Author"):
            affiliation = author.findtext("AffiliationInfo/Affiliation") or ""
            name = f"{author.findtext('ForeName') or ''} {author.findtext('LastName') or ''}".strip()
            if name and affiliation:
                if not any(keyword in affiliation.lower() for keyword in ["university", "college", "institute", "school", "hospital", "lab"]):
                    authors.append(name)
                    companies.append(affiliation)
                if "@" in affiliation and email is None:
                    email = affiliation.split()[-1]

        if authors:
            papers.append({
                "PubmedID": pubmed_id,
                "Title": title,
                "Publication Date": pub_date,
                "Non-academic Author(s)": ", ".join(authors),
                "Company Affiliation(s)": ", ".join(companies),
                "Corresponding Author Email": email or "N/A",
            })
    return papers