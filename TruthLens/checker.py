import requests

def check_news(text):

    keywords = text.split()[:8]
    query = " ".join(keywords)

    url = f"https://newsapi.org/v2/everything?q={query}&apiKey=2c8c4d3a-87a0-4e92-bf6f-7a42cde62cc5"

    response = requests.get(url).json()

    articles = response.get("totalResults",0)

    if articles > 20:
        probability_fake = 10
    elif articles > 5:
        probability_fake = 40
    else:
        probability_fake = 80

    return probability_fake, articles