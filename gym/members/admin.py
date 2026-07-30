from django.contrib import admin

from .models import MemberProfile


@admin.register(MemberProfile)
class MemberProfileAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "height",
        "weight",
        "birth_date",
    )

    search_fields = (
        "user__username",
        "user__first_name",
        "user__last_name",
    )

    list_filter = (
        "birth_date",
    )