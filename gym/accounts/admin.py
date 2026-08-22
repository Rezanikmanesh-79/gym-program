from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User
from members.models import MemberProfile
from trainers.models import TrainerProfile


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

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)

        if obj.role == User.Role.MEMBER:
            MemberProfile.objects.get_or_create(
                user=obj
            )

        elif obj.role == User.Role.TRAINER:
            TrainerProfile.objects.get_or_create(
                user=obj
            )