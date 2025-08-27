import requests
import datetime

#config
TELEGRAM_TOKEN ="8373103235:AAG4pU4pquRhcAf9ZUlnfGrWNZGERUOZXrk"
CHAT_ID = "7213060242"
WEATHER_API_KEY = "31a00e6e33d84a7e4cc068a04b7a45ec"
NEWS_API_KEYS = "69129519780b4af79bb1e66ac1c2c50e"
CITY = "bhubaneswar"
COUNTRY = "US"

## get weather info
def get_weather():
    weather_url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={WEATHER_API_KEY}"
    res = requests.get(weather_url).json()

    if "main" not in res:
        return f"⚠️ Weather API error: {res.get('message', 'Unknown error')}" 
    
    temp = res["main"]["temp"] - 273.45
    desc = res["weather"][0]["description"].capitalize()
    humidity = res["main"]["humidity"]
    return f"Weather in {CITY}:\nTemperature: {temp:.2f}°C\nDescription: {desc}\nHumidity: {humidity}%\n"

## get news info
def get_news():
    news_url = f"https://newsapi.org/v2/top-headlines?country={COUNTRY}&apiKey={NEWS_API_KEYS}"
    res = requests.get(news_url).json()

    # Debugging
    print("DEBUG News Response:", res)

    if res.get("status") != "ok":
        return f"⚠️ News API error: {res.get('message', 'Unknown error')}"

    articles = res.get("articles", [])[:5]
    if not articles:
        return "⚠️ No news articles found."

    news_message = "Top 5 News Headlines:\n"
    for i, article in enumerate(articles, 1):
        news_message += f"{i}. {article['title']}\n"
    return news_message


## send message to telegram
def send_telegram_message(message):
    telegram_url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        'chat_id': CHAT_ID,
        'text': message,
        
    }
    requests.post(telegram_url, data=payload)

if __name__ == "__main__":
    today = datetime.datetime.now().strftime("%d %b %Y")
    message = f"📅 {today}\n\n{get_weather()}\n\n{get_news()}"
    send_telegram_message(message)
    
    