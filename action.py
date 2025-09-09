import texttospeech
import speechtotext

def Action(data):
    user_data = str(data).lower()
    if "what is your name" in user_data:
        return "My name is Jarvis."
    elif "how are you" in user_data:
        return "I am fine, thank you."
    elif "who made you" in user_data:
        return "I was created by Your Name."
    elif "what can you do" in user_data:
        return "I can assist you with various tasks like answering questions, providing information, and more."
    elif "tell me a joke" in user_data:
        return "Why did the scarecrow win an award? Because he was outstanding in his field!"
    elif "time" in user_data:
        from datetime import datetime
        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")
        return f"The current time is {current_time}."
    elif "date" in user_data:
        from datetime import date
        today = date.today()
        return f"Today's date is {today}."
    elif "exit" in user_data:
        return "Goodbye!"
    elif "open google" in user_data:
        import webbrowser
        webbrowser.open("https://www.google.com")
        return "Opening Google."
    elif "open youtube" in user_data:
        import webbrowser
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube."
    elif "news" in user_data:
        try:
            import requests
            response = requests.get("https://newsapi.org/v2/top-headlines?country=us&apiKey=YOUR_API_KEY")
            news_data = response.json()
            articles = news_data.get("articles", [])
            if articles:
                headlines = [article["title"] for article in articles[:3]]
                return "Here are the top news headlines: " + ", ".join(headlines)
            else:
                return "Sorry, I couldn't find any news articles."
        except Exception:
            return "Sorry, I couldn't retrieve the news."
    elif "shutdown the pc" in user_data:
        import os
        os.system("shutdown /s /t 1")
        return "Shutting down the PC."
    elif "play music" in user_data:
        import webbrowser
        webbrowser.open("https://www.gaana.com")
        return "Playing music."
    elif "weather" in user_data:
        try:
            import requests
            city = "Coimbatore"
            url = f"https://wttr.in/{city}?format=3"
            response = requests.get(url)
            if response.status_code == 200:
                return response.text
            else:
                return "Sorry, I couldn't retrieve the weather information."
        except Exception:
            return "Sorry, I couldn't retrieve the weather information."
    else:
        return "Sorry, I didn't understand that."

