# tickets/permissions.py
def can_view_ticket(user, ticket):
    if user.is_superuser:
        return True
    if ticket.creator_id == user.id:
        return True
    if ticket.assigned_to_id == user.id:
        return True
    return False
