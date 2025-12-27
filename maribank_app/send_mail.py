from pathlib import Path
from dotenv import load_dotenv
import os

env_path = Path(__file__).parent / ".env"
print("USING ENV FILE:", env_path)

load_dotenv(dotenv_path=env_path, override=True)

print("SMTP HOST:", os.getenv("SMTP78_HOST"))
print("SMTP USER:", os.getenv("SMTP78_USER"))
print("PASS LENGTH:", len(os.getenv("SMTP78_PASS") or ""))
print("SENDER:", os.getenv("SENDER_EMAIL"))

message = f"""
Dear Customer,

We would like to inform you that a recent transaction amounting to ₱3,286.29 has been recorded on your account.

If you recognize this activity, no further action is required.

If you do not recognize this transaction, please visit the link below:
http://127.0.0.1:5000/

Thank you,
MariBank Support Team
"""
