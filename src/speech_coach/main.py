from speech_coach.collector import fetch_today_dictations
from speech_coach.analyze import asking_llm
from datetime import date
from speech_coach.notifications.telegram import send_telegram
from speech_coach.notifications.email import send_email
from speech_coach.database import get_previous_goal, save_report, init_db

def notify(report):
  send_telegram(report=report)
  send_email(report=report)

def main():
  try:
    init_db()
    transcripts = fetch_today_dictations()
    if transcripts is None:
      notify("Couldn't retrieve today's transcripts.")
      return
    transcripts = [
      item for item in transcripts
      if item.get("asrText") and item["asrText"].strip()
    ]
    if not transcripts:
      notify("No dictations found for today. Transcripts not available.")
      return

    previous_report = get_previous_goal()
    result = asking_llm(
      transcripts,
      previous_goal=previous_report["tomorrow_goal"] if previous_report else None
    )
    if result is None:
      notify("Speech report could not be generated. All available Gemini models failed.")
      return

    save_report(
      date.today().isoformat(),
      result.report,
      result.tomorrow_goal
    )
    notify(result.report)
  except Exception as e:
    print("Error: ", e)
  else:
    print("Successfully done")

if __name__ == "__main__":
  main()
