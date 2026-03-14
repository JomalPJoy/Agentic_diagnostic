
# Example PubMed E-utilities fetch

import requests

def fetch_pubmed(query):

    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"

    params = {
        "db": "pubmed",
        "term": query,
        "retmax": 5,
        "retmode": "json"
    }

    r = requests.get(url, params=params)

    return r.json()
