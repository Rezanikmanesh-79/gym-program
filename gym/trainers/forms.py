from django import forms
from .models import TrainerProfile


class TrainerProfileForm(forms.ModelForm):

    class Meta:
        model = TrainerProfile

        fields = (
            "bio",
            "specialization",
            "experience_years",
        )


    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)


        for name, field in self.fields.items():

            if isinstance(field.widget, forms.Textarea):
                field.widget.attrs.update({
                    "class": "textarea",
                    "placeholder": field.label
                })

            elif isinstance(field.widget, forms.Select):
                field.widget.attrs.update({
                    "class": "select"
                })

            else:
                field.widget.attrs.update({
                    "class": "input",
                    "placeholder": field.label
                })