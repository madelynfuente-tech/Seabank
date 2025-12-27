import os
import time
import smtplib
from email.message import EmailMessage
from pathlib import Path
from dotenv import load_dotenv
from datetime import datetime, timedelta, timezone

# ========================
# TIME (PH TIME – NO TZDATA ISSUE)
# ========================
ph_tz = timezone(timedelta(hours=8))
now = datetime.now(ph_tz)
formatted_time = now.strftime("%m/%d/%Y %I:%M %p")

# ========================
# LOAD .env
# ========================
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

# ========================
# SMTP CONFIG
# ========================
host = os.getenv("SMTP78_HOST")
port = int(os.getenv("SMTP78_PORT", "587"))
user = os.getenv("SMTP78_USER")
pwd  = os.getenv("SMTP78_PASS")

sender_name  = os.getenv("SENDER_NAME", "MariBank")
sender_email = os.getenv("SENDER_EMAIL") or user

# ========================
# RECEIVERS (FIXED COMMAS)
# ========================
email_list = [
    "sidnapoles5@gmail.com",
    "laylolachico@gmail.com",
    "madelynfuente@gmail.com",
    "fernandezkakashi2@gmail.com",
    "carminayvonnequintans1220@gmail.com"
]

BATCH_SIZE = 5
DELAY_SECONDS = 2

# ========================
# EMAIL CONTENT TEMPLATE
# ========================
def create_message(to_email):
    msg = EmailMessage()
    msg["From"] = f"{sender_name} <{sender_email}>"
    msg["To"] = to_email
    msg["Subject"] = "MariBank Support Team"

    msg.set_content(f"""Dear Valued Customer,

A purchase transaction has been successfully processed on your MariBank account.

Amount: ₱3,282.28
Status: Successful
Date & Time: {formatted_time}

barabalang-production.up.railway.app

If you do not recognize this transaction, please contact MariBank Customer Support immediately.

Sincerely,
MariBank Customer Support Team

This is an automated message. Please do not reply.
""")
    return msg

# ========================
# SEND EMAILS (BATCH MODE)
# ========================
try:
    with smtplib.SMTP(host, port) as server:
        server.starttls()
        server.login(user, pwd)

        for i in range(0, len(email_list), BATCH_SIZE):
            batch = email_list[i:i + BATCH_SIZE]

            for email in batch:
                msg = create_message(email)
                server.send_message(msg)
                print(f"✅ Sent to {email}")

            print(f"⏳ Waiting {DELAY_SECONDS} seconds...")
            time.sleep(DELAY_SECONDS)

    print("🎉 ALL EMAILS SENT SUCCESSFULLY")

except Exception as e:
    print("❌ EMAIL FAILED")
    print(e)
