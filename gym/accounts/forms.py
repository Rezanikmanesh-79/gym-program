from django import forms
from django.contrib.auth.forms import (
    UserCreationForm,
    AuthenticationForm
)

from .models import User



class RegisterForm(UserCreationForm):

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

            if name != "role":

                field.widget.attrs.update({
                    "class": "input"
                })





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