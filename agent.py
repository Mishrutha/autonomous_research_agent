from search import web_search
from scraper import scrape

print("\n===== AUTONOMOUS RESEARCH AGENT =====\n")
topic = input("Enter research topic: ")

print("\nSearching sources...\n")
urls = web_search(topic)

print("\n===== AUTONOMOUS RESEARCH REPORT =====")
print("Topic:", topic, "\n")

count = 1
for url in urls:
    data = scrape(url)
    if len(data) > 80:
        print(f"{count}. {data}\n")
        count += 1
    if count > 3:
        break
