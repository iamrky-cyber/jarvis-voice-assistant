# Jarvis: desktop voice assistant

A Windows voice assistant written in Python with a PyQt5 interface.

## Setup (Windows, Python 3.12)

    py -3.12 -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    python Jarvis2.py

Click **Start**, then say "hello". Speech recognition needs an internet connection.

## Features
- Tested: voice input, spoken replies, GUI
- Included: Wikipedia, Google and YouTube search, calculator, time and date, jokes, screenshots, camera, location, opening apps
- Need extra setup: email, news, PDF reading (`book.pdf`)

## Voice commands
Say **"hello"** or **"wake up"** first.

| Say | What happens |
|---|---|
| "good morning" / "good evening" | Greets you |
| "what's the time" / "today's date" | Tells time or date |
| "math", then e.g. "12 plus 5", "square root of 16", "factorial of 5" | Calculator |
| "wikipedia Albert Einstein" | Short Wikipedia summary |
| "open google" / "open youtube" | Opens in browser |
| "search on google", then your query | Google search |
| "play on youtube", then a song name | Plays it |
| "close chrome" | Closes all Chrome windows |
| "open notepad" / "close notepad" | Notepad |
| "open command prompt" | Command Prompt |
| "open camera" | Webcam (Esc to close) |
| "mobile camera" | Phone camera via IP Webcam (edit the URL in code; Q to close) |
| "take a screenshot", then a file name | Saves a screenshot |
| "switch the window" | Alt+Tab |
| "ip address" | Your IP address |
| "my location" | Approximate city and country |
| "tell me a joke" | A joke |
| "instagram profile" | Opens a profile (type the username in the terminal) |
| "whatsapp", then a name and message | Sends a WhatsApp message |
| "send email", then the message | Sends email (needs setup) |
| "tell me news" | Headlines (needs API key) |
| "read pdf" | Reads a page of `book.pdf` (type the page number) |
| "hide" / "visible" | Hides or unhides files in the project folder |
| "shutdown the system" | Shuts down the PC |
| "bye" / "exit" / "quit" | Ends the session |

## WhatsApp contacts
Saved in `contacts.json` by default. MySQL is also supported (not in use currently): set `JARVIS_USE_MYSQL=1` and `JARVIS_DB_PASSWORD`, then create the table:

    CREATE DATABASE jarvis;
    USE jarvis;
    CREATE TABLE whatsapp (Phone_no BIGINT, Name VARCHAR(50) PRIMARY KEY);

Enter numbers without +91. WhatsApp Web must be logged in.

## Settings (environment variables)
`JARVIS_EMAIL`, `JARVIS_EMAIL_PASSWORD`, `JARVIS_EMAIL_TO`, `NEWS_API_KEY`, `JARVIS_DB_PASSWORD`, `JARVIS_PDF`

## Not in use yet (can be implemented)
- Voice games (`game.py`): needs `playsound`, `Pillow` and `pynput`
- Translation: needs a compatible `googletrans` setup
- Spoken weather at startup, "how to" answers, music playback, restart and sleep commands
- Some images, sounds and GIFs in `extrafiles/`

**Careful:** the "hide" and "shutdown" voice commands act on your real files and PC.

## Author
Raman Kumar Yadav