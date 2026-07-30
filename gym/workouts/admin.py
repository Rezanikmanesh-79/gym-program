from django.contrib import admin

from .models import (
    WorkoutPlan,
    WorkoutDay,
    Exercise,
)


class WorkoutDayInline(admin.TabularInline):

    model = WorkoutDay

    extra = 1



@admin.register(WorkoutPlan)
class WorkoutPlanAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "member",
        "trainer",
        "is_active",
        "created_at",
    )

    list_filter = (
        "is_active",
        "created_at",
    )

    search_fields = (
        "title",
        "member__user__username",
        "trainer__username",
    )

    inlines = [
        WorkoutDayInline
    ]



class ExerciseInline(admin.TabularInline):

    model = Exercise

    extra = 1



@admin.register(WorkoutDay)
class WorkoutDayAdmin(admin.ModelAdmin):

    list_display = (
        "plan",
        "day_name",
        "order",
    )

    inlines = [
        ExerciseInline
    ]



@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "sets",
        "reps",
        "rest_time",
    )

    search_fields = (
        "name",
    )