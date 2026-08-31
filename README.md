<div align="center">

# 🤖 JARVIS — Python Voice Assistant

**A fully voice-controlled desktop assistant built with Python.**  
Wake it up, give commands, and let it do the work.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![Platform](https://img.shields.io/badge/Platform-Windows-informational?style=for-the-badge&logo=windows)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)

</div>

---

## ✨ Features

| Feature | Command Example |
|---|---|
| 🌐 **Open Websites** | *"Jarvis, open YouTube"* |
| 🎵 **Play Music** | *"Jarvis, play Skyfall"* |
| 🔍 **YouTube Search** (fallback) | *"Jarvis, play any song name"* |
| 📰 **Live Top News** | *"Jarvis, latest news"* |
| 🧠 **AI Answers (Gemini)** | *"Jarvis, what is machine learning?"* |
| 🕐 **Current Time** | *"Jarvis, what's the time?"* |
| 📅 **Current Date** | *"Jarvis, what's today's date?"* |
| ❓ **Help** | *"Jarvis, help"* |
| 🔴 **Exit** | *"Jarvis, exit"* |

---

## 🏗️ Project Structure

```
Jarvis/
│
├── main.py            # Core engine — wake word, TTS, command processor
├── musiclib.py        # Song name → YouTube URL dictionary
│
├── requirements.txt   # Runtime dependencies
├── .env.example       # API key template (copy to .env)
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

---

## ⚙️ How It Works

```
You say "Jarvis"
       │
       ▼
  Wake word detected ──► Speaks: "Yes sir, how can I help you?"
       │
       ▼
  Listens for command
       │
       ├──► "open <site>"     → Opens browser URL
       ├──► "play <song>"     → YouTube link or search fallback
       ├──► "latest news"     → NewsAPI headlines (interactive)
       ├──► "time / date"     → Speaks current time/date
       ├──► "help"            → Lists all commands
       ├──► "exit / quit"     → Graceful shutdown
       └──► anything else     → Gemini AI answers it ✨
```

---

## 🚀 Setup & Installation

### 1. Prerequisites
- **Windows 10/11** (required — uses Windows SAPI5 TTS engine)
- **Python 3.8+**
- A working **microphone**

### 2. Clone the Repository

```bash
git clone https://github.com/SahilSuman888/Jarvis.git
cd Jarvis
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

> **Note:** If `PyAudio` fails to install, download the matching `.whl` from  
> [Unofficial Windows Binaries](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio)  
> and install it with: `pip install PyAudio‑0.2.14‑cpXX‑cpXX‑win_amd64.whl`

### 5. Configure API Keys

```bash
copy .env.example .env
```

Open `.env` and fill in your keys:

```env
# Free key from https://newsapi.org/register
NEWS_API_KEY=your_newsapi_key_here

# Free key from https://aistudio.google.com/app/apikey
GEMINI_API_KEY=your_gemini_api_key_here
```

> **Gemini API key is optional.** Without it, Jarvis still works — it just won't answer unknown questions.

### 6. Run Jarvis 🎉

```bash
python main.py
```

Say **"Jarvis"** and give your command!

---

## 🎵 Supported Songs (Built-in)

Jarvis has these songs pre-mapped to YouTube. Say *"play \<song name\>"*:

| Song | Artist |
|---|---|
| Raat Akeli Thi | Bollywood |
| Balam Pichkari | Bollywood |
| Kesariya | Bollywood |
| Tum Hi Ho | Bollywood |
| Chaiyya Chaiyya | Bollywood |
| Skyfall | Adele |
| Shape of You | Ed Sheeran |
| Blinding Lights | The Weeknd |
| Bohemian Rhapsody | Queen |
| Hotel California | Eagles |
| Believer | Imagine Dragons |
| *...and many more!* | |

> **Any other song?** Just say it — Jarvis will search YouTube automatically! 🔍

---

## 🌐 Supported Websites

| Command | Opens |
|---|---|
| *"open google"* | google.com |
| *"open youtube"* | youtube.com |
| *"open linkedin"* | linkedin.com |
| *"open gmail"* | mail.google.com |
| *"open github"* | github.com |
| *"open whatsapp"* | web.whatsapp.com |
| *"open instagram"* | instagram.com |
| *"open twitter"* | twitter.com |
| *"open reddit"* | reddit.com |
| *"open netflix"* | netflix.com |

---

## ➕ Adding More Songs

Open `musiclib.py` and add entries to the `music` dictionary:

```python
music = {
    # existing songs...
    "tum hi ho": "https://www.youtube.com/watch?v=Umqb9KENgmk",

    # Your new song:
    "your song name": "https://www.youtube.com/watch?v=VIDEO_ID",
}
```

---

## 🛠️ Tech Stack

| Library | Purpose |
|---|---|
| `SpeechRecognition` | Converts voice to text (Google Web Speech API) |
| `PyAudio` | Microphone audio capture |
| `win32com.client` | Windows SAPI5 text-to-speech (fast, no subprocess) |
| `requests` | HTTP — NewsAPI & Gemini AI calls |
| `webbrowser` | Opens URLs in the default browser |
| `python-dotenv` | Loads API keys from `.env` file |

---

## 🔮 Roadmap / Ideas

- [ ] GUI dashboard (Tkinter / PyQt)
- [ ] Wake word using offline model (Picovoice Porcupine)
- [ ] Spotify / local music player integration
- [ ] Email reading & sending
- [ ] Weather forecast command
- [ ] Reminder / alarm system
- [ ] Multi-language support

---

## 🤝 Contributing

Contributions are welcome! Here's how:

1. Fork the repo
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Commit your changes: `git commit -m "Add my feature"`
4. Push to the branch: `git push origin feature/my-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** — you are free to use, modify, and distribute it.

---

## 👤 Author

**Sahil Suman**  
🔗 [GitHub](https://github.com/SahilSuman888)

---

<div align="center">

⭐ **If you found this useful, please give it a star!** ⭐

</div>
