from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    class Role(models.TextChoices):
        ADMIN = "admin", "مدیر"
        TRAINER = "trainer", "مربی"
        MEMBER = "member", "ورزشکار"

    email = models.EmailField(
        unique=True,
    )
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.MEMBER,
    )


    phone_number = models.CharField(
        max_length=11,
        unique=True,
        blank=True,
        null=True,
    )


    is_verified = models.BooleanField(
        default=False,
    )


    created_at = models.DateTimeField(
        auto_now_add=True,
    )


    updated_at = models.DateTimeField(
        auto_now=True,
    )


    def __str__(self):
        return self.username