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

from .mixins import (
    TrainerOwnedQuerysetMixin,
    TrainerOwnedParentMixin,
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
    """
    این ویو دو تا شرط جدا داره: هم باید مربی باشه (نقش)، هم
    باید member انتخابی مال همین مربی باشه (مالکیت) — به همین
    خاطر از mixin عمومی استفاده نکردیم و دستی نگه‌ش داشتیم.
    """

    model = WorkoutPlan
    form_class = WorkoutPlanForm
    template_name = "workouts/create_plan.html"

    def dispatch(self, request, *args, **kwargs):

        if not hasattr(request.user, "trainer_profile"):
            return redirect("members:dashboard")
        self.member = get_object_or_404(
        MemberProfile,
        id=kwargs["member_id"],
        trainer_history__trainer__user=request.user,
        trainer_history__is_active=True,
        )

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.member = self.member
        form.instance.trainer = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy(
            "workouts:member_workouts",
            kwargs={"member_id": self.member.id}
        )



class WorkoutPlanUpdateView(LoginRequiredMixin, TrainerOwnedQuerysetMixin, UpdateView):

    model = WorkoutPlan
    form_class = WorkoutPlanForm
    template_name = "workouts/update_plan.html"
    owner_lookup_field = "trainer"

    def get_success_url(self):
        return reverse_lazy(
            "workouts:detail",
            kwargs={"pk": self.object.id}
        )



class WorkoutPlanDeleteView(LoginRequiredMixin, TrainerOwnedQuerysetMixin, DeleteView):

    model = WorkoutPlan
    template_name = "workouts/delete_plan.html"
    owner_lookup_field = "trainer"

    def get_success_url(self):
        return reverse_lazy("trainers:members")



class WorkoutDetailView(LoginRequiredMixin, DetailView):
    """
    اینجا هم مربی و هم عضو باید ببینن، پس منطقش با mixin بالا فرق
    داره (OR نه AND) — عمداً دست نخورده نگه داشته شده.
    """

    model = WorkoutPlan
    template_name = "workouts/detail.html"
    context_object_name = "workout"

    def get_queryset(self):
        return WorkoutPlan.objects.filter(
            Q(trainer=self.request.user) |
            Q(member__user=self.request.user)
        )



class WorkoutDayCreateView(LoginRequiredMixin, TrainerOwnedParentMixin, CreateView):

    model = WorkoutDay
    form_class = WorkoutDayForm
    template_name = "workouts/create_day.html"

    parent_model = WorkoutPlan
    parent_lookup_kwarg = "plan_id"
    parent_owner_field = "trainer"
    parent_attr = "plan"

    def form_valid(self, form):
        form.instance.plan = self.plan
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy(
            "workouts:detail",
            kwargs={"pk": self.plan.id}
        )



class WorkoutDayUpdateView(LoginRequiredMixin, TrainerOwnedQuerysetMixin, UpdateView):

    model = WorkoutDay
    form_class = WorkoutDayForm
    template_name = "workouts/update_day.html"
    owner_lookup_field = "plan__trainer"

    def get_success_url(self):
        return reverse_lazy(
            "workouts:detail",
            kwargs={"pk": self.object.plan.id}
        )



class WorkoutDayDetailView(LoginRequiredMixin, DetailView):
    """
    مثل WorkoutDetailView، هم مربی هم عضو باید ببینن.
    """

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



class ExerciseCreateView(LoginRequiredMixin, TrainerOwnedParentMixin, CreateView):
    """
    این همون باگ اصلی بود: قبلاً چک مالکیت فقط توی form_valid بود،
    یعنی روی GET اصلاً چکی نمی‌شد. الان با TrainerOwnedParentMixin
    توی dispatch (که هم روی GET هم POST اجرا می‌شه) چک می‌شه.
    """

    model = Exercise
    form_class = ExerciseForm
    template_name = "workouts/create_exercise.html"

    parent_model = WorkoutDay
    parent_lookup_kwarg = "day_id"
    parent_owner_field = "plan__trainer"
    parent_attr = "day"

    def form_valid(self, form):
        form.instance.workout_day = self.day
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy(
            "workouts:detail",
            kwargs={"pk": self.day.plan.id}
        )



class ExerciseUpdateView(LoginRequiredMixin, TrainerOwnedQuerysetMixin, UpdateView):

    model = Exercise
    form_class = ExerciseForm
    template_name = "workouts/update_exercise.html"
    owner_lookup_field = "workout_day__plan__trainer"

    def get_success_url(self):
        return reverse_lazy(
            "workouts:detail",
            kwargs={"pk": self.object.workout_day.plan.id}
        )



class ExerciseDeleteView(LoginRequiredMixin, TrainerOwnedQuerysetMixin, DeleteView):

    model = Exercise
    template_name = "workouts/delete_exercise.html"
    owner_lookup_field = "workout_day__plan__trainer"

    def get_success_url(self):
        return reverse_lazy(
            "workouts:detail",
            kwargs={"pk": self.object.workout_day.plan.id}
        )