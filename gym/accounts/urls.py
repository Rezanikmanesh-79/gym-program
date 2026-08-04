from django.urls import path

from .views import (
    HomeView,
    UserLoginView,
    RegisterView,
    ProfileView,
    VerifyNoticeView,
    activate,
)

from django.contrib.auth.views import LogoutView


app_name = "accounts"


urlpatterns = [

    path(
        "register/",
        RegisterView.as_view(),
        name="register"
    ),

    path(
        "login/",
        UserLoginView.as_view(),
        name="login"
    ),

    path(
        "logout/",
        LogoutView.as_view(
            next_page="accounts:login"
        ),
        name="logout"
    ),

    path(
        "profile/",
        ProfileView.as_view(),
        name="profile"
    ),

    path(
        "verify-notice/",
        VerifyNoticeView.as_view(),
        name="verify_notice"
    ),

    path(
        "activate/<uid>/<token>/",
        activate,
        name="activate"
    ),

    path(
        "",
        HomeView.as_view(),
        name="home"
    ),
]