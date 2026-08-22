from django import forms
from .models import (
    WorkoutPlan,
    WorkoutDay,
    Exercise,
)


class WorkoutPlanForm(forms.ModelForm):

    class Meta:

        model = WorkoutPlan

        fields = (
            "title",
            "description",
        )


    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)


        self.fields["title"].widget.attrs.update({
            "class": "input",
            "placeholder": "عنوان برنامه"
        })


        self.fields["description"].widget.attrs.update({
            "class": "textarea",
            "placeholder": "توضیحات برنامه"
        })



class WorkoutDayForm(forms.ModelForm):

    class Meta:

        model = WorkoutDay

        fields = (
            "day_name",
            "order",
        )


    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)


        self.fields["day_name"].widget.attrs.update({
            "class": "input",
            "placeholder": "نام روز"
        })


        self.fields["order"].widget.attrs.update({
            "class": "input",
            "placeholder": "ترتیب روز"
        })



class ExerciseForm(forms.ModelForm):

    class Meta:

        model = Exercise

        fields = (
            "name",
            "sets",
            "reps",
            "rest_time",
            "video_link",
            "notes",
        )


    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)


        for name, field in self.fields.items():

            if name == "notes":

                field.widget.attrs.update({
                    "class": "textarea",
                    "placeholder": "توضیحات حرکت"
                })

            elif name == "video_link":

                field.widget.attrs.update({
                    "class": "input",
                    "placeholder": "لینک ویدیوی آموزشی (اختیاری)"
                })

            else:

                field.widget.attrs.update({
                    "class": "input"
                })