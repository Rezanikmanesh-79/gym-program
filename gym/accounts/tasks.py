from celery import shared_task
from django.contrib.auth import get_user_model

from .utils import send_activation_email


User = get_user_model()


@shared_task
def send_activation_email_task(user_id):

    try:
        user = User.objects.get(
            id=user_id
        )

    except User.DoesNotExist:
        return "User not found"


    send_activation_email(user)

    return "Email sent"