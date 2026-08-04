from django.core.mail import EmailMessage
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.conf import settings

from .tokens import account_activation_token


def send_activation_email(user):

    subject = "فعال سازی حساب کاربری باشگاه"


    message = render_to_string(
        "accounts/email_activation.html",
        {
            "user": user,
            "domain": settings.DOMAIN,
            "uid": urlsafe_base64_encode(
                force_bytes(user.pk)
            ),
            "token": account_activation_token.make_token(user),
        }
    )


    email = EmailMessage(
        subject,
        message,
        to=[user.email]
    )


    email.content_subtype = "html"


    email.send()