print("S096 Zainab Khan")
import requests
from bs4 import BeautifulSoup

url = "https://www.wikipedia.org/"
headers = {"User-Agent": "Mozilla/5.0"}

soup = BeautifulSoup(requests.get(url, headers=headers).text, "html.parser")

print("First 3 Paragraphs:")
for p in soup.find_all("p")[:3]:
    print(p.get_text(strip=True))

print("\nImage URLs:")
for img in soup.find_all("img"):
    print(img.get("src"))

print("\nTotal Links:", len(soup.find_all("a")))

print("\nHeadings:")
for h in soup.find_all(["h1", "h2", "h3"]):
    print(h.get_text(strip=True))

print("\nLanguages:")
for lang in soup.select(".link-box"):
    print(lang.get_text(" ", strip=True))
