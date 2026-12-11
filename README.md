# Jarvis - a voice assistant in Python

A small Jarvis-style (Iron Man) voice assistant, built step by step in plain Python.
You speak, it understands, runs a local command or asks an LLM, and answers out loud.

## How it works

```
Microphone --> speech-to-text (Groq Whisper) --> text
                                                  |    
                                     +------------v------------+
                                     | Is it a local command?  |
                                     +-----+--------------+----+
                                       yes |              | no
                                comenzi.py |              +--> LLM (Groq, with chat history)
                                           |                       |
                                           +--> reply text <-------+
                                                     |
                                          text-to-speech (pyttsx3) --> Speaker
```

- **Speech-to-text:** the microphone is recorded with `sounddevice`, saved as a `.wav` file and sent to Whisper on Groq. Very short or very quiet recordings are ignored.
- **LLM:** Groq chat model. The conversation history is a plain list of messages that is sent with every request, so the assistant remembers what was said before. Old messages are trimmed after 20.
- **Local commands:** handled in Python, before the LLM, so they are instant and use no tokens.
- **Text-to-speech:** `pyttsx3`, which uses the voices installed in Windows. This part is easy to replace (see below).

## Project structure

| File | What it does |
|---|---|
| `main.py` | Main loop. Connects the other modules. |
| `stt.py` | Records the microphone and transcribes it with Whisper. |
| `llm.py` | Talks to the Groq LLM and keeps the conversation history. |
| `comenzi.py` | Local commands (time, date, open apps, Google search). |
| `tts.py` | Speaks the reply. |
| `.env.example` | Template for the API key file. |

Each module exposes one simple function (`stt.asculta()`, `llm.intreaba(text)`, `comenzi.incearca(text)`, `tts.vorbeste(text)`), so one part can be replaced without touching the others.

## Setup (Windows)

1. Get a Groq API key from [console.groq.com](https://console.groq.com).
2. Clone the repo and open a terminal in its folder.
3. Create and activate a virtual environment (optional, but recommended):
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
4. Install the dependencies:
   ```
   pip install -r requirements.txt
   ```
5. Create the `.env` file from the template and put your key in it:
   ```
   copy .env.example .env
   ```
   The file must contain one line: `GROQ_API_KEY=your_key_here`
6. Run it:
   ```
   python main.py
   ```

**Never commit your `.env` file.** It is listed in `.gitignore`.

## Usage

- Press **Enter** with an empty line to speak, then press **Enter** again when you are done.
- Or type a message instead.
- Type `exit` to quit.

Local commands (spoken or typed, in English):

| Say | What happens |
|---|---|
| "Open Notepad" / "Calculator" / "Chrome" / "Spotify" | Opens the app |
| "Search for chocolate cake on Google" / "Google funny cats" | Opens a Google search |
| "What time is it?" | Tells the time |
| "What day is it today?" | Tells the day and date |

Anything else goes to the LLM. To add an app, add one line to the `APLICATII` dictionary in `comenzi.py`.

## Configuration

- **Model:** the `MODEL` constant in `llm.py`. Groq retires models from time to time, so check their model list if you get a "model not found" error.
- **Microphone sensitivity:** `PRAG_VOLUM` in `stt.py`.
- **Voice speed:** the `rate` property in `tts.py`.

## Known limitations

- The voice is provisional (`pyttsx3` with the default Windows voice).
- Push-to-talk only: there is no wake word yet.
- Local commands are not added to the conversation history.
- Windows only (`os.startfile` is used to open apps).

## Roadmap

- A better voice (replace only `tts.py`)
- Custom personality and commands
- Simple animated circle interface

## Privacy note

Audio recordings are sent to Groq for transcription, and messages are sent to Groq for the answers. The temporary `inregistrare.wav` file stays on your computer and is ignored by Git.