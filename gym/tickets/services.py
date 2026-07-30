# tickets/services.py
from django.core.exceptions import PermissionDenied
from .models import Ticket, TicketMessage


def create_ticket(*, user, title, description, category, priority):
    ticket = Ticket.objects.create(
        creator=user,
        title=title,
        description=description,
        category=category,
        priority=priority
    )
    return ticket


def add_message(*, user, ticket, body, internal=False):
    if internal and ticket.assigned_to != user and not user.is_superuser:
        raise PermissionDenied("Not allowed")

    return TicketMessage.objects.create(
        ticket=ticket,
        author=user,
        body=body,
        is_internal=internal
    )


def change_status(*, user, ticket, status):
    if ticket.assigned_to != user and not user.is_superuser:
        raise PermissionDenied("Not allowed")

    ticket.status = status
    ticket.save(update_fields=["status"])
