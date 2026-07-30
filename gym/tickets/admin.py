# tickets/admin.py
from django.contrib import admin
from .models import Ticket, TicketMessage, Category


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "status", "priority", "assigned_to", "created_at")
    list_filter = ("status", "priority", "category")
    search_fields = ("title", "description")
    raw_id_fields = ("creator", "assigned_to")


admin.site.register(TicketMessage)
admin.site.register(Category)
