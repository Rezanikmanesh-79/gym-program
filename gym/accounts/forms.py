from django import forms
from django.contrib.auth.forms import (
    UserCreationForm,
    AuthenticationForm,
    PasswordResetForm,
)
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string

from .models import User


class RegisterForm(UserCreationForm):

    role = forms.ChoiceField(
        choices=[
            (User.Role.TRAINER, "مربی"),
            (User.Role.MEMBER, "ورزشکار"),
        ]
    )


    class Meta:
        model = User

        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
            "phone_number",
            "role",
            "password1",
            "password2",
        )


    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():

            field.widget.attrs.update({
                "class": "input"
            })


        self.fields["email"].required = True



class LoginForm(AuthenticationForm):

    role = forms.ChoiceField(
        choices=[
            (User.Role.TRAINER, "مربی"),
            (User.Role.MEMBER, "ورزشکار"),
        ],
        widget=forms.Select(
            attrs={
                "class": "select"
            }
        )
    )


    username = forms.CharField(
        widget=forms.TextInput(
            attrs={
                "class": "input",
                "placeholder": "Username",
            }
        )
    )


    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "class": "input",
                "placeholder": "Password",
            }
        )
    )


    def confirm_login_allowed(self, user):

        super().confirm_login_allowed(user)


        if not user.is_verified:

            raise forms.ValidationError(
                "ابتدا ایمیل خود را تایید کنید."
            )



class CustomPasswordResetForm(PasswordResetForm):

    def send_mail(
        self,
        subject_template_name,
        email_template_name,
        context,
        from_email,
        to_email,
        html_email_template_name=None,
    ):

        subject = render_to_string(
            subject_template_name,
            context
        )

        subject = "".join(
            subject.splitlines()
        )


        text_content = render_to_string(
            email_template_name,
            context
        )


        email = EmailMultiAlternatives(
            subject,
            text_content,
            from_email,
            [to_email],
        )


        if html_email_template_name:

            html_content = render_to_string(
                html_email_template_name,
                context
            )


            email.attach_alternative(
                html_content,
                "text/html"
            )


        email.send()