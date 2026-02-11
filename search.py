from ddgs import DDGS

BLOCKED = ["nytimes", "pinterest", "linkedin", "quora"]

def web_search(query):
    urls = []
    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=10):
            link = r["href"]
            if not any(b in link.lower() for b in BLOCKED):
                urls.append(link)
    return urls
