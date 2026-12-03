import time

from email_breaches import check_email

def check_emails(emails, api_key):
    for i, email in enumerate(emails):
        if i:
            time.sleep(1.5)
        check_email(email, api_key)
