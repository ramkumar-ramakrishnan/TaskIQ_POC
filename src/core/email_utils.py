import ssl
from email.message import EmailMessage
import aiosmtplib
from core.config import settings


async def send_error_email(subject: str, body: str):
    message = EmailMessage()
    message["From"] = settings.SMTP_USER
    message["To"] = settings.ALERT_RECIPIENT
    message["Subject"] = f"POC ALERT: {subject}"
    message.set_content(body)

    try:
        await aiosmtplib.send(
            message,
            hostname=settings.SMTP_HOST,
            port=settings.SMTP_PORT,
            username=settings.SMTP_USER,
            password=settings.SMTP_PASSWORD,
            start_tls=True,
        )
        print(f"[EMAIL] Alert sent to {settings.ALERT_RECIPIENT}")
    except Exception as e:
        print(f"[EMAIL ERROR] Failed to send alert: {e}")
