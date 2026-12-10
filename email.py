import smtplib
import ssl
from email.message import EmailMessage
from getpass import getpass

sender = "your_email@gmail.com"
receiver = "receiver_email@gmail.com"
password = getpass("Gmail App password:").replace(" ", "").strip()

msg = EmailMessage()
msg["Subject"] = "Test Email"
msg["From"] = sender
msg["To"] = receiver
msg.set_content("Hello!\nThis email is sent using Python SMTP.")

try:
    context = ssl.create_default_context()
    with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as server:
        server.starttls(context=context)
        server.login(sender, password)
        server.send_message(msg)

    print("Email sent successfully!")

except smtplib.SMTPAuthenticationError:
    print("Login fail: email ID or App password is wrong")