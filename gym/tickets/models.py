# tickets/models.py
from django.db import models
from django.conf import settings
from django.utils import timezone
from datetime import timedelta

User = settings.AUTH_USER_MODEL


class Category(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title


class Ticket(models.Model):

    class Status(models.TextChoices):
        OPEN = "open", "باز"
        IN_PROGRESS = "in_progress", "در حال انجام"
        WAITING = "waiting_user", "منتظر کاربر"
        RESOLVED = "resolved", "حل شده"
        CLOSED = "closed", "بسته شده"

    class Priority(models.IntegerChoices):
        LOW = 1, "کم"
        MEDIUM = 2, "متوسط"
        HIGH = 3, "زیاد"
        CRITICAL = 4, "بحرانی"

    title = models.CharField(max_length=200)
    description = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.OPEN
    )
    priority = models.IntegerField(
        choices=Priority.choices,
        default=Priority.MEDIUM
    )

    creator = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="tickets_created"
    )
    assigned_to = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="tickets_assigned"
    )

    category = models.ForeignKey(Category, on_delete=models.PROTECT)

    sla_due_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def set_sla(self):
        sla_map = {
            self.Priority.LOW: timedelta(days=3),
            self.Priority.MEDIUM: timedelta(days=2),
            self.Priority.HIGH: timedelta(hours=12),
            self.Priority.CRITICAL: timedelta(hours=4),
        }
        self.sla_due_at = timezone.now() + sla_map[self.priority]

    def save(self, *args, **kwargs):
        if not self.sla_due_at:
            self.set_sla()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"#{self.id} - {self.title}"


class TicketMessage(models.Model):
    ticket = models.ForeignKey(
        Ticket,
        on_delete=models.CASCADE,
        related_name="messages"
    )
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    body = models.TextField()

    is_internal = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message by {self.author}"
