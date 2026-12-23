import os
import re
import html
import httpx
def format_telegram_report(report: str) -> str:
    # Escape special HTML characters
    report = html.escape(report)

    # Convert Markdown headings to HTML bold
    report = re.sub(
        r"\*\*(.*?)\*\*",
        r"<b>\1</b>",
        report
    )

    return report
def send_telegram(report: str):
  token = os.environ["TELEGRAM_BOT_TOKEN"]
  chat_id = os.environ["TELEGRAM_CHAT_ID"]
  url = f"https://api.telegram.org/bot{token}/sendMessage"
  response = httpx.post(
    url,
    json={
      "chat_id": chat_id,
      "text": format_telegram_report(report),
      "parse_mode": "HTML"
    },
    timeout=30
  )
  response.raise_for_status()
  return response.json()
