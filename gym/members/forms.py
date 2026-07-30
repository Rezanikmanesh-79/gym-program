from django import forms
from .models import MemberProfile


class MemberProfileForm(forms.ModelForm):

    class Meta:
        model = MemberProfile
        fields = (
            "avatar",
            "birth_date",
            "height",
            "weight",
            "goal",
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["avatar"].widget.attrs.update({
            "class": "input",
        })

        self.fields["birth_date"].widget = forms.DateInput(
            attrs={
                "type": "date",
                "class": "input",
            }
        )

        self.fields["height"].widget.attrs.update({
            "class": "input",
            "placeholder": "قد (سانتی‌متر)",
        })

        self.fields["weight"].widget.attrs.update({
            "class": "input",
            "placeholder": "وزن (کیلوگرم)",
        })

        self.fields["goal"].widget.attrs.update({
            "class": "select",
        })