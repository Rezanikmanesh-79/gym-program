from django.urls import path, reverse_lazy
from django.contrib.auth import views as auth_views
from django.contrib.auth.views import LogoutView

from .views import (
    HomeView,
    UserLoginView,
    RegisterView,
    ProfileView,
    VerifyNoticeView,
    activate,
    CustomPasswordResetView,
)


app_name = "accounts"


urlpatterns = [

    # Home
    path(
        "",
        HomeView.as_view(),
        name="home"
    ),


    # Register
    path(
        "register/",
        RegisterView.as_view(),
        name="register"
    ),


    # Login
    path(
        "login/",
        UserLoginView.as_view(),
        name="login"
    ),


    # Logout
    path(
        "logout/",
        LogoutView.as_view(
            next_page="accounts:login"
        ),
        name="logout"
    ),


    # Profile Redirect
    path(
        "profile/",
        ProfileView.as_view(),
        name="profile"
    ),


    # Verify Notice
    path(
        "verify-notice/",
        VerifyNoticeView.as_view(),
        name="verify_notice"
    ),


    # Email Activation
    path(
        "activate/<uid>/<token>/",
        activate,
        name="activate"
    ),



    # =========================
    # Password Reset
    # =========================


    path(
        "password-reset/",
        CustomPasswordResetView.as_view(
            template_name="password_reset/password_reset_form.html",

            email_template_name=(
                "password_reset/password_reset_email.html"
            ),

            html_email_template_name=(
                "password_reset/password_reset_email.html"
            ),

            subject_template_name=(
                "password_reset/password_reset_subject.txt"
            ),

            success_url=reverse_lazy(
                "accounts:password_reset_done"
            ),
        ),
        name="password_reset",
    ),



    path(
        "password-reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name=(
                "password_reset/password_reset_done.html"
            )
        ),
        name="password_reset_done",
    ),



    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name=(
                "password_reset/password_reset_confirm.html"
            ),

            success_url=reverse_lazy(
                "accounts:password_reset_complete"
            ),
        ),
        name="password_reset_confirm",
    ),



    path(
        "reset/done/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name=(
                "password_reset/password_reset_complete.html"
            )
        ),
        name="password_reset_complete",
    ),

]