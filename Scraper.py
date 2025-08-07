import requests
from bs4 import BeautifulSoup

url = "https://www.bbc.com/news"
headers = {"User-Agent": "Mozilla/5.0"}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
    
    # Grab all h1, h2, h3 tags
    headlines = soup.find_all(["h1", "h2", "h3"])
    
    with open("headlines.txt", "w", encoding="utf-8") as f:
        count = 0
        for tag in headlines:
            text = tag.get_text(strip=True)
            if text and len(text) > 10:  # Avoid short/empty text
                count += 1
                f.write(f"{count}. {text}\n")

    print(f"✅ Saved {count} headlines to headlines.txt")
else:
    print("❌ Failed to fetch BBC News page. Status Code:", response.status_code)
