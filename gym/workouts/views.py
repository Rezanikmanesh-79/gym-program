from django.views.generic import (
    CreateView,
    DetailView,
    ListView,
    DeleteView,
    UpdateView,
)

from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.db.models import Q

from .models import (
    WorkoutPlan,
    WorkoutDay,
    Exercise,
)

from .forms import (
    WorkoutPlanForm,
    WorkoutDayForm,
    ExerciseForm,
)

from members.models import MemberProfile



class MemberWorkoutListView(LoginRequiredMixin, ListView):

    model = WorkoutPlan

    template_name = "workouts/workoutplan_list.html"

    context_object_name = "workouts"


    def get_queryset(self):

        member_id = self.kwargs["member_id"]

        return WorkoutPlan.objects.filter(
            Q(member__user=self.request.user) |
            Q(trainer=self.request.user),
            member_id=member_id,
            is_active=True
        ).prefetch_related(
            "days__exercises"
        )



class WorkoutPlanCreateView(LoginRequiredMixin, CreateView):

    model = WorkoutPlan

    form_class = WorkoutPlanForm

    template_name = "workouts/create_plan.html"


    def dispatch(self, request, *args, **kwargs):

        if not hasattr(request.user, "trainer_profile"):
            return redirect("members:dashboard")

        self.member = get_object_or_404(
            MemberProfile,
            id=kwargs["member_id"]
        )

        return super().dispatch(
            request,
            *args,
            **kwargs
        )


    def form_valid(self, form):

        form.instance.member = self.member

        form.instance.trainer = self.request.user

        return super().form_valid(form)


    def get_success_url(self):

        return reverse_lazy(
            "workouts:member_workouts",
            kwargs={
                "member_id": self.member.id
            }
        )



class WorkoutPlanUpdateView(LoginRequiredMixin, UpdateView):

    model = WorkoutPlan

    form_class = WorkoutPlanForm

    template_name = "workouts/update_plan.html"


    def get_queryset(self):

        return WorkoutPlan.objects.filter(
            trainer=self.request.user
        )


    def get_success_url(self):

        return reverse_lazy(
            "workouts:detail",
            kwargs={
                "pk": self.object.id
            }
        )



class WorkoutPlanDeleteView(LoginRequiredMixin, DeleteView):

    model = WorkoutPlan

    template_name = "workouts/delete_plan.html"


    def get_queryset(self):

        return WorkoutPlan.objects.filter(
            trainer=self.request.user
        )


    def get_success_url(self):

        return reverse_lazy(
            "trainers:members"
        )



class WorkoutDetailView(LoginRequiredMixin, DetailView):

    model = WorkoutPlan

    template_name = "workouts/detail.html"

    context_object_name = "workout"


    def get_queryset(self):

        return WorkoutPlan.objects.filter(
            Q(trainer=self.request.user) |
            Q(member__user=self.request.user)
        )



class WorkoutDayCreateView(LoginRequiredMixin, CreateView):

    model = WorkoutDay

    form_class = WorkoutDayForm

    template_name = "workouts/create_day.html"


    def dispatch(self, request, *args, **kwargs):

        self.plan = get_object_or_404(
            WorkoutPlan,
            id=kwargs["plan_id"],
            trainer=request.user
        )

        return super().dispatch(
            request,
            *args,
            **kwargs
        )


    def form_valid(self, form):

        form.instance.plan = self.plan

        return super().form_valid(form)


    def get_success_url(self):

        return reverse_lazy(
            "workouts:detail",
            kwargs={
                "pk": self.plan.id
            }
        )



class WorkoutDayUpdateView(LoginRequiredMixin, UpdateView):

    model = WorkoutDay

    form_class = WorkoutDayForm

    template_name = "workouts/update_day.html"


    def get_queryset(self):

        return WorkoutDay.objects.filter(
            plan__trainer=self.request.user
        )


    def get_success_url(self):

        return reverse_lazy(
            "workouts:detail",
            kwargs={
                "pk": self.object.plan.id
            }
        )



class ExerciseCreateView(LoginRequiredMixin, CreateView):

    model = Exercise

    form_class = ExerciseForm

    template_name = "workouts/create_exercise.html"


    def form_valid(self, form):

        day = get_object_or_404(
            WorkoutDay,
            id=self.kwargs["day_id"],
            plan__trainer=self.request.user
        )

        form.instance.workout_day = day

        return super().form_valid(form)


    def get_success_url(self):

        return reverse_lazy(
            "workouts:detail",
            kwargs={
                "pk": self.object.workout_day.plan.id
            }
        )



class ExerciseUpdateView(LoginRequiredMixin, UpdateView):

    model = Exercise

    form_class = ExerciseForm

    template_name = "workouts/update_exercise.html"


    def get_queryset(self):

        return Exercise.objects.filter(
            workout_day__plan__trainer=self.request.user
        )


    def get_success_url(self):

        return reverse_lazy(
            "workouts:detail",
            kwargs={
                "pk": self.object.workout_day.plan.id
            }
        )



class ExerciseDeleteView(LoginRequiredMixin, DeleteView):

    model = Exercise

    template_name = "workouts/delete_exercise.html"


    def get_queryset(self):

        return Exercise.objects.filter(
            workout_day__plan__trainer=self.request.user
        )


    def get_success_url(self):

        return reverse_lazy(
            "workouts:detail",
            kwargs={
                "pk": self.object.workout_day.plan.id
            }
        )



class WorkoutDayDetailView(LoginRequiredMixin, DetailView):

    model = WorkoutDay

    template_name = "workouts/day_detail.html"

    context_object_name = "day"


    def get_queryset(self):

        return WorkoutDay.objects.filter(
            Q(plan__trainer=self.request.user) |
            Q(plan__member__user=self.request.user)
        ).prefetch_related(
            "exercises"
        )
