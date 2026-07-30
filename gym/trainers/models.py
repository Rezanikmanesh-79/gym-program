# trainers/models.py

from django.db import models
from accounts.models import User
from members.models import MemberProfile


class TrainerProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="trainer_profile"
    )

    bio = models.TextField(
        blank=True
    )

    specialization = models.CharField(
        max_length=200,
        blank=True
    )

    experience_years = models.PositiveIntegerField(
        default=0
    )


    def __str__(self):
        return self.user.get_full_name()



class TrainerAssignment(models.Model):

    member = models.ForeignKey(
        MemberProfile,
        on_delete=models.CASCADE,
        related_name="trainer_history"
    )

    trainer = models.ForeignKey(
        TrainerProfile,
        on_delete=models.CASCADE,
        related_name="assigned_members"
    )

    is_active = models.BooleanField(
        default=True
    )

    assigned_at = models.DateTimeField(
        auto_now_add=True
    )

    ended_at = models.DateTimeField(
        blank=True,
        null=True
    )


    def __str__(self):
        return f"{self.member} -> {self.trainer}"