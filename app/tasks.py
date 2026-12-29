import os

import resend
from dotenv import load_dotenv

load_dotenv()  # inicializando variables de entorno, load_dotenv carga en memoria, posiblemente migrar tmb a basessetings de pydantic?

EMAIL_FROM = os.environ["EMAIL_FROM"]


resend.api_key = os.environ["RESEND_API_KEY"]


def send_order_confirmation(order_confirmation: dict, client_email: str):
    return resend.Emails.send(
        {
            "from": f"{EMAIL_FROM}",
            "to": f"{client_email}",
            "subject": "Confirmation order",
            "html": f"<p>Thanks for your purchase, your order has been processed and your order confirmation is <strong>{order_confirmation}</strong>!</p>",
        }
    )
