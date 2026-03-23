import smtplib
import os
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

def send_email(to_email, name, message):
    msg = MIMEText(f"""
                Hola {name},

                Hemos recibido tu mensaje:
                "{message}"

                Te responderemos pronto.
                """)

    msg["Subject"] = "Confirmación de contacto"
    msg["From"] = os.getenv("EMAIL_USER")
    msg["To"] = to_email

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(
            os.getenv("EMAIL_USER"),
            os.getenv("EMAIL_PASS")
        )
        server.send_message(msg)