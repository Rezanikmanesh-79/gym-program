from django import forms
from .models import Ticket


class TicketCreateForm(forms.ModelForm):

    class Meta:
        model = Ticket

        fields = [
            "title",
            "description",
            "category",
            "priority",
        ]


    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)


        for name, field in self.fields.items():

            if name == "description":

                field.widget.attrs.update({
                    "class": "textarea",
                    "placeholder": "توضیحات مشکل یا درخواست خود را بنویسید..."
                })

            elif isinstance(field.widget, forms.Select):

                field.widget.attrs.update({
                    "class": "select"
                })

            else:

                field.widget.attrs.update({
                    "class": "input"
                })