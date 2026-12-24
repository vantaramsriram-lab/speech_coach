# Speech Coach

A personal AI-powered speech coach for Wispr Flow users that analyzes daily dictations and delivers actionable communication feedback through Telegram and email.

## Features

- Identifies filler words, repetitions, and sentence structure issues.
- Evaluates grammar and communication clarity.
- Tracks daily improvement and suggests goals for the next day.
- Supports Gemini model fallback.
- Limits transcript input to 20,000 characters.
- Sends a notification when no transcripts are available or all models fail.

## Tech Stack

Python · Gemini API · SQLite · Telegram Bot API · SMTP · uv

## Windows Setup

### 1. Prerequisites

- Wispr Flow installed on Windows
- Git
- Python 3.13+
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

### 2. Clone and install

Open PowerShell and run:

```powershell
git clone https://github.com/vantaramsriram-lab/speech_coach.git
cd speech_coach
uv sync
```

### 3. Configure environment variables

Create a `.env` file:

```powershell
Copy-Item .env.example .env
```

Fill in the following credentials:

```dotenv
GEMINI_API_KEY=your_api_key

TELEGRAM_BOT_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id

EMAIL_SENDER=your_email@gmail.com
EMAIL_RECEIVER=your_email@gmail.com
EMAIL_APP_PASSWORD=your_app_password
```

- **Gemini:** Generate an API key from [Google AI Studio](https://aistudio.google.com/apikey).
- **Telegram:** Create a bot using [@BotFather](https://t.me/BotFather), start a conversation with it, and obtain your chat ID.
- **Email:** Enable Google's two-step verification and generate an [App Password](https://myaccount.google.com/apppasswords).

Both Telegram and email credentials are required.

### 4. Run the application

```powershell
uv run speech-coach
```

The application automatically initializes its local SQLite database and reuses it for subsequent runs.

## Daily Automation

Use Windows Task Scheduler to automatically generate your daily report.

1. Open **Task Scheduler**.
2. Select **Create Basic Task**.
3. Name the task `Speech Coach`.
4. Set the trigger to **Daily** at your preferred time.
5. Select **Start a program**.

Configure the action as follows:

| Field | Value |
|---|---|
| Program/script | Absolute path to `uv.exe` |
| Add arguments | `run speech-coach` |
| Start in | Absolute path to the project folder |

To find the path to `uv.exe`, run:

```powershell
(Get-Command uv).Source
```

To find the project folder path, run:

```powershell
(Get-Location).Path
```

Finish the setup and manually run the scheduled task once to verify it works.

The computer must be available at the scheduled time.

## Privacy and Limitations

- Wispr Flow's local database is accessed in read-only mode.
- Dictation transcripts are sent to Gemini for analysis.
- Reports are stored locally in SQLite and delivered through Telegram and email.
- If transcripts exceed 20,000 characters, only the most recent portion is analyzed.
- Feedback is based on transcribed text, not audio.
- Avoid including sensitive or confidential information in your dictations.

This is an independent project and is not affiliated with Wispr Flow.

## License

[MIT License](LICENSE)
