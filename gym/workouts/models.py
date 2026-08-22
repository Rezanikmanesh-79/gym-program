from django.db import models

from accounts.models import User
from members.models import MemberProfile



class WorkoutPlan(models.Model):

    member = models.ForeignKey(
        MemberProfile,
        on_delete=models.CASCADE,
        related_name="workout_plans"
    )

    trainer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="created_workout_plans"
    )


    title = models.CharField(
        max_length=200
    )


    description = models.TextField(
        blank=True
    )


    start_date = models.DateField(
        auto_now_add=True
    )


    is_active = models.BooleanField(
        default=True
    )


    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return f"{self.title} - {self.member.user.username}"





class WorkoutDay(models.Model):

    plan = models.ForeignKey(
        WorkoutPlan,
        on_delete=models.CASCADE,
        related_name="days"
    )


    day_name = models.CharField(
        max_length=100
    )


    order = models.PositiveIntegerField(
        default=1
    )


    def __str__(self):
        return self.day_name





class Exercise(models.Model):

    workout_day = models.ForeignKey(
        WorkoutDay,
        on_delete=models.CASCADE,
        related_name="exercises"
    )

    name = models.CharField(
        max_length=100
    )

    sets = models.PositiveSmallIntegerField(
        default=3
    )

    reps = models.PositiveSmallIntegerField(
        default=10
    )

    rest_time = models.PositiveSmallIntegerField(
        default=60,
        help_text="Rest time in seconds"
    )

    video_link = models.URLField(
        max_length=500,
        blank=True,
        help_text="لینک ویدیوی آموزشی حرکت (اختیاری)"
    )

    notes = models.TextField(
        blank=True
    )

    def __str__(self):
        return self.name