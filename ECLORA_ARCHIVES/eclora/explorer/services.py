import json
from difflib import SequenceMatcher
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

def matches(q, items):
    q = q.lower()
    exact = [i for i in items if q in f"{i.title} {i.description} {i.agency} {i.category}".lower()]
    if exact:
        return exact
    def score(i):
        words = [i.title.lower()] + i.title.lower().split()
        return max(SequenceMatcher(None, q, w).ratio() for w in words)
    return [i for i in items if score(i) >= 0.75]

def wikipedia(q):
    url = "https://en.wikipedia.org/w/api.php?" + urlencode({"action": "query", "list": "search", "srsearch": q + " space", "srlimit": 5, "format": "json"})
    req = Request(url, headers={"User-Agent": "EcloraStudentProject/1.0"})
    with urlopen(req, timeout=6) as r:
        found = json.load(r)["query"]["search"]
    return [{"title": x["title"], "source_url": "https://en.wikipedia.org/wiki/" + quote(x["title"].replace(" ", "_"))} for x in found]
