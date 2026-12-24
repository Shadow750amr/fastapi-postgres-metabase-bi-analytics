import os
import resend

resend.api_key = os.environ["RESEND_API_KEY"]

def send_order_confirmation(order_confirmation:dict):
    r = resend.Emails.send({
    "from": "onboarding@resend.dev",
    "to": "rmarcoa098@gmail.com",
    "subject": "Hello World",
    "html": f"<p>Order processed, your order confirmation is <strong>{order_confirmation}</strong>!</p>"
    })
