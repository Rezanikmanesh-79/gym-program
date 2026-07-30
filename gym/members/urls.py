from django.urls import path

from .views import (
    MemberProfileCreateView,
    MemberProfileView,
    MemberProfileUpdateView,
    MemberDashboardView,
    SelectTrainerView,
    AssignTrainerView,
)


app_name = "members"


urlpatterns = [

    path(
        "dashboard/",
        MemberDashboardView.as_view(),
        name="dashboard"
    ),


    path(
        "create-profile/",
        MemberProfileCreateView.as_view(),
        name="create"
    ),


    path(
        "profile/",
        MemberProfileView.as_view(),
        name="profile"
    ),


    path(
        "profile/update/",
        MemberProfileUpdateView.as_view(),
        name="update"
    ),


    path(
        "select-trainer/",
        SelectTrainerView.as_view(),
        name="select_trainer"
    ),


    path(
        "assign-trainer/",
        AssignTrainerView.as_view(),
        name="assign_trainer"
    ),

]