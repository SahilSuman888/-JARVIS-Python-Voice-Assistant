"""
Jarvis Voice Assistant — main.py
---------------------------------
A Python-based voice assistant that responds to the wake word "Jarvis"
and supports browser control, music playback, live news, and AI-powered
responses via Google Gemini.

Author : Sahil Suman
GitHub : https://github.com/SahilSuman888
"""

import speech_recognition as sr
import webbrowser
import win32com.client
import musiclib
import requests
import os
import time
import urllib.parse
from dotenv import load_dotenv

# ── Environment ──────────────────────────────────────────────────────────────
load_dotenv()

NEWS_API_KEY   = os.getenv("NEWS_API_KEY", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

# ── TTS Engine (SAPI5 via win32com — no subprocess overhead) ──────────────────
_speaker = win32com.client.Dispatch("SAPI.SpVoice")

# ── Speak ────────────────────────────────────────────────────────────────────

def speak(text: str) -> None:
    """Convert text to speech using Windows SAPI5 (no PowerShell subprocess)."""
    print(f"[Jarvis] {text}")
    try:
        _speaker.Speak(text)
    except Exception as e:
        print(f"[speak error] {e}")

# ── Speech Recognition helper ────────────────────────────────────────────────

def listen(prompt: str = "", timeout: int = 5, phrase_limit: int = 8) -> str:
    """
    Listen to the microphone and return recognised text.
    Returns an empty string on failure.
    """
    r = sr.Recognizer()
    if prompt:
        print(f"[Listen] {prompt}")
    try:
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source, duration=0.5)
            audio = r.listen(source, timeout=timeout, phrase_time_limit=phrase_limit)
        return r.recognize_google(audio)
    except sr.WaitTimeoutError:
        print("[Listen] Timed out waiting for speech.")
        return ""
    except sr.UnknownValueError:
        print("[Listen] Could not understand audio.")
        return ""
    except Exception as e:
        print(f"[Listen error] {e}")
        return ""

# ── Gemini AI ────────────────────────────────────────────────────────────────

def ask_gemini(question: str) -> str:
    """
    Send a question to Google Gemini 1.5 Flash via REST API.
    Returns the answer text, or an empty string if unavailable.
    """
    if not GEMINI_API_KEY:
        return ""
    try:
        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            f"gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
        )
        payload = {
            "contents": [{"parts": [{"text": question}]}]
        }
        resp = requests.post(url, json=payload, timeout=10)
        data = resp.json()
        answer = (
            data["candidates"][0]["content"]["parts"][0]["text"]
            .strip()
        )
        # Keep spoken answer concise (first 3 sentences)
        sentences = answer.split(". ")
        return ". ".join(sentences[:3]).strip()
    except Exception as e:
        print(f"[Gemini error] {e}")
        return ""

# ── News ─────────────────────────────────────────────────────────────────────

def get_news() -> None:
    """Fetch top US headlines from NewsAPI and read them aloud interactively."""
    if not NEWS_API_KEY:
        speak("News API key is missing. Please add NEWS_API_KEY to your dot env file.")
        return
    try:
        url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWS_API_KEY}"
        print("[News] Fetching headlines...")
        response = requests.get(url, timeout=10)
        articles = response.json().get("articles", [])

        if not articles:
            speak("Sorry, I couldn't find any news right now.")
            return

        speak(f"Here are today's top {min(len(articles), 10)} headlines.")

        for i, article in enumerate(articles[:10], start=1):
            title = article.get("title", "").split(" - ")[0]  # strip source name
            if not title:
                continue
            speak(f"Headline {i}: {title}")

            if i == len(articles[:10]):
                speak("That's all the news for now.")
                break

            speak("Say next for the next headline, or stop to exit news.")
            ans = listen(prompt="Waiting for next/stop...")
            if ans.lower() not in ["next", "yes", "haan", "aage", "continue"]:
                speak("Okay, stopping news.")
                break

    except requests.exceptions.ConnectionError:
        speak("No internet connection. Cannot fetch news.")
    except Exception as e:
        print(f"[News error] {e}")
        speak("Sorry, I had trouble fetching the news.")

# ── Command Processor ─────────────────────────────────────────────────────────

SUPPORTED_COMMANDS = {
    "open google"   : "https://www.google.com/",
    "open youtube"  : "https://www.youtube.com/",
    "open linkedin" : "https://www.linkedin.com/feed/",
    "open gmail"    : "https://mail.google.com/mail/u/0/",
    "open github"   : "https://github.com/",
    "open whatsapp" : "https://web.whatsapp.com/",
    "open instagram": "https://www.instagram.com/",
    "open twitter"  : "https://twitter.com/",
    "open reddit"   : "https://www.reddit.com/",
    "open netflix"  : "https://www.netflix.com/",
}

def process_command(command: str) -> bool:
    """
    Process a voice command and execute the appropriate action.
    Returns True if the assistant should exit, False otherwise.
    """
    cmd = command.lower().strip()
    print(f"[Command] '{cmd}'")

    # ── Exit ──────────────────────────────────────────────────────────────────
    if any(word in cmd for word in ["exit", "quit", "stop", "bye", "goodbye", "shutdown"]):
        speak("Goodbye sir. Have a great day!")
        return True  # signal to exit

    # ── Help ──────────────────────────────────────────────────────────────────
    if "help" in cmd or "what can you do" in cmd:
        speak(
            "Here is what I can do. "
            "I can open websites like Google, YouTube, LinkedIn, Gmail, GitHub and more. "
            "I can play songs from my music library or search YouTube for any song. "
            "I can read the latest news headlines. "
            "I can also answer general questions using Gemini A I. "
            "Just say Jarvis followed by your command."
        )
        return False

    # ── Open websites ─────────────────────────────────────────────────────────
    for phrase, url in SUPPORTED_COMMANDS.items():
        if phrase in cmd:
            speak(f"Opening {phrase.replace('open ', '')} sir.")
            webbrowser.open(url)
            return False

    # ── Play music ────────────────────────────────────────────────────────────
    if cmd.startswith("play"):
        parts = cmd.split(" ", 1)
        if len(parts) > 1:
            song = parts[1].strip()
            link = musiclib.music.get(song)
            if link:
                speak(f"Playing {song} sir.")
                webbrowser.open(link)
            else:
                # Fallback — YouTube search
                speak(f"I don't have {song} in my library. Searching YouTube for you sir.")
                search_url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(song)
                webbrowser.open(search_url)
        else:
            speak("Please tell me which song to play.")
        return False

    # ── News ──────────────────────────────────────────────────────────────────
    if "news" in cmd:
        speak("Sure sir, fetching the latest news.")
        get_news()
        return False

    # ── Time ──────────────────────────────────────────────────────────────────
    if "time" in cmd:
        current_time = time.strftime("%I:%M %p")
        speak(f"The current time is {current_time} sir.")
        return False

    # ── Date ──────────────────────────────────────────────────────────────────
    if "date" in cmd or "today" in cmd:
        current_date = time.strftime("%A, %B %d, %Y")
        speak(f"Today is {current_date} sir.")
        return False

    # ── Gemini AI fallback ────────────────────────────────────────────────────
    if GEMINI_API_KEY:
        speak("Let me think about that sir.")
        answer = ask_gemini(command)
        if answer:
            speak(answer)
        else:
            speak("I'm sorry, I couldn't get an answer right now.")
    else:
        speak(
            f"I'm sorry, I don't know how to handle that command. "
            "Say help to hear what I can do."
        )

    return False

# ── Main Loop ─────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    speak("Initializing Jarvis. All systems ready.")
    print("=" * 50)
    print("  JARVIS Voice Assistant — Active")
    print("  Say 'Jarvis' to wake me up.")
    print("  Say 'help' after waking to see commands.")
    print("=" * 50)

    while True:
        print("\n[Standby] Listening for wake word...")
        word = listen(timeout=10, phrase_limit=3)

        if not word:
            continue  # nothing heard — keep listening

        if "jarvis" in word.lower():
            speak("Yes sir, how can I help you?")

            command = listen(prompt="Listening for command...", timeout=8, phrase_limit=10)

            if command:
                should_exit = process_command(command)
                if should_exit:
                    break
            else:
                speak("I didn't catch that sir. Please try again.")