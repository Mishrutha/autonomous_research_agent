import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
import requests
from bs4 import BeautifulSoup
import re

def scrape(url):
    try:
        response = requests.get(url, verify=False, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        paragraphs = soup.find_all("p")
        result = ""

        for p in paragraphs:
            text = p.get_text().strip()
            text = re.sub(r"\s+", " ", text)

            if len(text) > 60:
                result += text + " "
                if len(result) > 350:
                    break

        return result[:400]

    except:
        return ""
