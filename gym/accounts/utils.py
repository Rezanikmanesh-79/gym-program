from django.core.mail import EmailMessage
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.conf import settings
from .tokens import account_activation_token


def send_activation_email(user):

    subject = "فعال سازی حساب کاربری باشگاه"

    uid = urlsafe_base64_encode(
        force_bytes(user.pk)
    )

    token = account_activation_token.make_token(
        user
    )

    message = render_to_string(
        "accounts/email_activation.html",
        {
            "user": user,
            "protocol": settings.PROTOCOL,
            "domain": f"{settings.DOMAIN}:{settings.PORT}",
            "uid": uid,
            "token": token,
        }
    )

    email = EmailMessage(
        subject=subject,
        body=message,
        from_email=settings.EMAIL_HOST_USER,
        to=[user.email],
    )

    email.content_subtype = "html"

    email.send(
        fail_silently=False
    )