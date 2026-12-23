from speech_coach.collector import fetch_today_dictations
from speech_coach.analyze import asking_llm
from datetime import date
from speech_coach.notifications.telegram import send_telegram
from speech_coach.notifications.email import send_email
from speech_coach.database import DailyReport, get_previous_goal, save_report, init_db
def main():
  try:
    init_db()
    previous_report = get_previous_goal()
    transcripts = fetch_today_dictations()
    if not transcripts:
      print("No dictations found for today.")
      return
    result = asking_llm(transcripts, previous_goal=previous_report["tomorrow_goal"] if previous_report else None)
    if not isinstance(result, DailyReport):
      raise ValueError("Invalid LLM response")
    save_report(
      date.today().isoformat(),
      result.report,
      result.tomorrow_goal
    )
    send_telegram(report=result.report)
    send_email(report=result.report)
  except Exception as e:
    print("Error: ", e)
  else:
    print("succesfully done")
if __name__ == "__main__":
  main()