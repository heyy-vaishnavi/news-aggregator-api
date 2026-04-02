import requests

API_KEY = "2593e5aa244d424ca7771f304d0c05f2"

def fetch_news():
    url = f"https://newsapi.org/v2/everything?q=india&apiKey={API_KEY}"
    
    response = requests.get(url)
    data = response.json()

    articles = []

    for item in data.get("articles", []):
        articles.append({
            "title": item.get("title"),
            "content": item.get("description"),
            "url": item.get("url"),
            "category": item.get("source", {}).get("name", "general")
        })

    return articles

    print("API RESPONSE:", data)