import requests
from bs4 import BeautifulSoup
import csv
import time

URL = "https://news.ycombinator.com/"

def fetch_headlines():
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        headlines = soup.select(".titleline a")

        data = []
        for item in headlines:
            title = item.get_text()
            link = item.get("href")
            data.append([title, link])

        return data

    except requests.exceptions.RequestException as e:
        print("❌ Error fetching website:", e)
        return []

def save_to_csv(headlines):
    with open("output/headlines.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Title", "Link"])
        writer.writerows(headlines)

    print("✅ Headlines saved to output/headlines.csv")

def main():
    print("⏳ Fetching headlines...")
    time.sleep(2)  # polite delay
    headlines = fetch_headlines()

    if headlines:
        save_to_csv(headlines)
    else:
        print("⚠️ No headlines found.")

if __name__ == "__main__":
    main()
