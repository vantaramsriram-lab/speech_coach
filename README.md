
# Speech Coach

An AI-powered speech coach for Wispr Flow users that analyzes daily dictations and delivers personalized communication feedback.

## Features

- Identifies filler words, repetitions, and speech breakdowns.
- Evaluates grammar, sentence structure, and clarity.
- Tracks daily improvement and sets actionable goals.
- Delivers reports through Telegram.

## Prerequisites

- Windows with Wispr Flow installed
- Python 3.13+
- [uv](https://docs.astral.sh/uv/)
- Gemini API key
- Telegram bot token and chat ID

## Setup

### 1. Clone and install

```bash
git clone https://github.com/vantaramsriram-lab/speech_coach.git
cd speech_coach
uv sync
```

### 2. Configure environment variables

Create a `.env` file in the project root.

```dotenv
GEMINI_API_KEY=your_api_key
TELEGRAM_BOT_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id
```

Get your Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey) and create a Telegram bot using @BotFather.

### 3. Initialize the database

```powershell
New-Item -ItemType Directory -Force data
uv run python -m speech_coach.database
```

This is a one-time setup.

or

The application automatically initializes its local SQLite database on the first run and reuses it for subsequent runs

### 4. Run the application

```bash
uv run speech-coach
```

## Daily Automation

Use Windows Task Scheduler to run the application every day at your preferred time.

| Setting | Value |
|---|---|
| Trigger | Daily at 11:00 PM |
| Program | Absolute path to uv.exe |
| Arguments | run speech-coach |
| Start in | Absolute path to the project folder |

## Privacy

Wispr Flow's local database is accessed in read-only mode. Transcripts are sent to Gemini for analysis, reports are stored locally, and feedback is delivered through Telegram or email.

This is an independent project and is not affiliated with Wispr Flow.
