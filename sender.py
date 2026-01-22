from email.message import EmailMessage
import ssl
import smtplib

email_sender = 'mnagfdsay0972132418@gmail.com'
email_pass = 'mkra psgs vekr yxxg'

# email_receiver = 'an332361@gmail.com'
email_receiver = 'mna6432141377@gmail.com'

subject = "Crush Backend projects with Eng.M.Nagy"
body = """
When you get a stuck, use M.Nagy's method.
"""

em = EmailMessage()
em['From'] = email_sender
em['To'] = email_receiver
em['Subject'] = subject
em.set_content(body)
context = ssl.create_default_context()

with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as smtp:
    smtp.login(email_sender, email_pass)
    smtp.sendmail(email_sender, email_receiver, em.as_string())



