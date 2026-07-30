from django.urls import path

from .views import (
    TrainerDashboardView,
    TrainerProfileCreateView,
    TrainerProfileView,
    TrainerProfileUpdateView,
    TrainerMembersView,
    TrainerMemberDetailView,
)


app_name = "trainers"


urlpatterns = [

    path(
        "dashboard/",
        TrainerDashboardView.as_view(),
        name="dashboard"
    ),


    path(
        "create-profile/",
        TrainerProfileCreateView.as_view(),
        name="create"
    ),


    path(
        "profile/",
        TrainerProfileView.as_view(),
        name="profile"
    ),


    path(
        "profile/update/",
        TrainerProfileUpdateView.as_view(),
        name="update"
    ),


    path(
        "members/",
        TrainerMembersView.as_view(),
        name="members"
    ),


    path(
        "member/<int:pk>/",
        TrainerMemberDetailView.as_view(),
        name="member_detail"
    ),

]