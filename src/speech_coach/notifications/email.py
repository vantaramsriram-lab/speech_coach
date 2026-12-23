import os
import smtplib
import markdown
from email.message import EmailMessage
from datetime import date
def send_email(report:str):
  sender = os.environ["EMAIL_SENDER"]
  receiver = os.environ["EMAIL_RECEIVER"]
  password = os.environ["EMAIL_APP_PASSWORD"]
  message = EmailMessage()
  message["Subject"] = f"Daily Speech Report - {date.today()}"
  message["From"] = sender
  message["To"] = receiver
  html_report = markdown.markdown(
        report,
        extensions=["nl2br"]
    )
  message.set_content(report)
  message.add_alternative(html_report, subtype="html")
  with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(sender, password)
    server.send_message(message)