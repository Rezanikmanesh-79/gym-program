from django.contrib import admin

from .models import TrainerProfile, TrainerAssignment


@admin.register(TrainerProfile)
class TrainerProfileAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "specialization",
        "experience_years",
    )

    search_fields = (
        "user__username",
        "user__first_name",
        "user__last_name",
        "specialization",
    )



@admin.register(TrainerAssignment)
class TrainerAssignmentAdmin(admin.ModelAdmin):

    list_display = (
        "member",
        "trainer",
        "is_active",
        "assigned_at",
    )

    list_filter = (
        "is_active",
        "assigned_at",
    )

    search_fields = (
        "member__user__username",
        "trainer__user__username",
    )