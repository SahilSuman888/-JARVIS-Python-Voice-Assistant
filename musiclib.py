"""
musiclib.py — Jarvis Music Library
------------------------------------
A dictionary mapping song names (lowercase) to their YouTube URLs.

HOW TO ADD A NEW SONG:
    1. Find the YouTube video URL for the song.
    2. Add a new entry below in the format:
           "song name in lowercase": "https://www.youtube.com/watch?v=...",
    3. When you say "Jarvis, play <song name>", Jarvis will open that URL.

NOTE: If a song is not found here, Jarvis will automatically search
      YouTube for it as a fallback.
"""

music = {
    # ── Bollywood ──────────────────────────────────────────────────────────────
    "raat akeli thi"        : "https://www.youtube.com/watch?v=1yzDUrFVAcU",
    "balam pichkari"        : "https://www.youtube.com/watch?v=OW0zhR5xtlE",
    "panvadi"               : "https://www.youtube.com/watch?v=usVq_4K_m_w",
    "kesariya"              : "https://www.youtube.com/watch?v=BddP6PYo2gs",
    "tum hi ho"             : "https://www.youtube.com/watch?v=Umqb9KENgmk",
    "jai ho"                : "https://www.youtube.com/watch?v=s3UVYhAMrPA",
    "chaiyya chaiyya"       : "https://www.youtube.com/watch?v=RI7l-yGbkV8",
    "dil se re"             : "https://www.youtube.com/watch?v=P06MkWNp2Dk",
    "ek ladki ko dekha"     : "https://www.youtube.com/watch?v=kxLYqJgWnHY",
    "gerua"                 : "https://www.youtube.com/watch?v=AEIVhBS6baE",
    "ghungroo"              : "https://www.youtube.com/watch?v=qFkNATkSUjA",
    "zinda"                 : "https://www.youtube.com/watch?v=gW4xQkMNqFc",

    # ── International ──────────────────────────────────────────────────────────
    "skyfall"               : "https://www.youtube.com/watch?v=DeumyOzKqgI",
    "shape of you"          : "https://www.youtube.com/watch?v=JGwWNGJdvx8",
    "blinding lights"       : "https://www.youtube.com/watch?v=4NRXx6U8ABQ",
    "stay"                  : "https://www.youtube.com/watch?v=GX3-ok-o6mc",
    "perfect"               : "https://www.youtube.com/watch?v=2Vv-BfVoq4g",
    "someone like you"      : "https://www.youtube.com/watch?v=hLQl3WQQoQ0",
    "rolling in the deep"   : "https://www.youtube.com/watch?v=rYEDA3JcQqw",
    "uptown funk"           : "https://www.youtube.com/watch?v=OPf0YbXqDm0",
    "happy"                 : "https://www.youtube.com/watch?v=y6Sxv-sUYtM",
    "believer"              : "https://www.youtube.com/watch?v=7wtfhZwyrcc",
    "thunder"               : "https://www.youtube.com/watch?v=fKopy74weus",
    "demons"                : "https://www.youtube.com/watch?v=mWRsgZuwf_8",
    "radioactive"           : "https://www.youtube.com/watch?v=ktvTqknDobU",
    "bohemian rhapsody"     : "https://www.youtube.com/watch?v=fJ9rUzIMcZQ",
    "hotel california"      : "https://www.youtube.com/watch?v=BciS5krYL80",
    "eye of the tiger"      : "https://www.youtube.com/watch?v=btPJPFnesV4",
}