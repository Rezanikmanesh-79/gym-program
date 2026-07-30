# members/models.py

from django.db import models
from accounts.models import User


class MemberProfile(models.Model):

    class Goal(models.TextChoices):
        WEIGHT_LOSS = "weight_loss", "کاهش وزن"
        MUSCLE_GAIN = "muscle_gain", "عضله سازی"
        FITNESS = "fitness", "فیتنس"


    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="member_profile"
    )


    avatar = models.ImageField(
        upload_to="members/",
        blank=True,
        null=True
    )


    birth_date = models.DateField(
        blank=True,
        null=True
    )


    height = models.PositiveSmallIntegerField(
        blank=True,
        null=True,
        help_text="Height in centimeters"
    )


    weight = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        blank=True,
        null=True,
        help_text="Weight in kilograms"
    )


    goal = models.CharField(
        max_length=30,
        choices=Goal.choices,
        blank=True,
        null=True
    )


    created_at = models.DateTimeField(
        auto_now_add=True
    )


    updated_at = models.DateTimeField(
        auto_now=True
    )


    @property
    def bmi(self):

        if self.height and self.weight:

            height_meter = self.height / 100

            return round(
                float(self.weight) / (height_meter ** 2),
                2
            )

        return None



    def __str__(self):

        return self.user.get_full_name() or self.user.username