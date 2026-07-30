from django.urls import path

from .views import (
    MemberWorkoutListView,
    WorkoutPlanCreateView,
    WorkoutPlanUpdateView,
    WorkoutPlanDeleteView,
    WorkoutDetailView,
    WorkoutDayCreateView,
    WorkoutDayUpdateView,
    WorkoutDayDetailView,
    ExerciseCreateView,
    ExerciseUpdateView,
    ExerciseDeleteView,
)


app_name = "workouts"


urlpatterns = [

    path(
        "member/<int:member_id>/",
        MemberWorkoutListView.as_view(),
        name="member_workouts"
    ),


    path(
        "member/<int:member_id>/create/",
        WorkoutPlanCreateView.as_view(),
        name="create_plan"
    ),


    path(
        "plan/<int:pk>/",
        WorkoutDetailView.as_view(),
        name="detail"
    ),


    path(
        "plan/<int:pk>/update/",
        WorkoutPlanUpdateView.as_view(),
        name="update_plan"
    ),


    path(
        "plan/<int:pk>/delete/",
        WorkoutPlanDeleteView.as_view(),
        name="delete_plan"
    ),


    path(
        "plan/<int:plan_id>/add-day/",
        WorkoutDayCreateView.as_view(),
        name="add_day"
    ),


    path(
        "day/<int:pk>/",
        WorkoutDayDetailView.as_view(),
        name="day_detail"
    ),


    path(
        "day/<int:pk>/update/",
        WorkoutDayUpdateView.as_view(),
        name="update_day"
    ),


    path(
        "day/<int:day_id>/add-exercise/",
        ExerciseCreateView.as_view(),
        name="add_exercise"
    ),


    path(
        "exercise/<int:pk>/update/",
        ExerciseUpdateView.as_view(),
        name="update_exercise"
    ),


    path(
        "exercise/<int:pk>/delete/",
        ExerciseDeleteView.as_view(),
        name="delete_exercise"
    ),

]