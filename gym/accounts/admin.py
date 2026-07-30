from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    fieldsets = UserAdmin.fieldsets + (
        (
            "Additional Information",
            {
                "fields": (
                    "role",
                    "phone_number",
                    "is_verified",
                    "created_at",
                    "updated_at",
                )
            }
        ),
    )


    readonly_fields = (
        "created_at",
        "updated_at",
    )