from django.views.generic import (
    CreateView,
    DetailView,
    UpdateView,
    TemplateView,
    ListView,
)

from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy

from .models import (
    TrainerProfile,
    TrainerAssignment,
)

from .forms import TrainerProfileForm

from members.models import MemberProfile



class TrainerDashboardView(LoginRequiredMixin, TemplateView):

    template_name = "trainers/dashboard.html"



class TrainerProfileCreateView(LoginRequiredMixin, CreateView):

    model = TrainerProfile

    form_class = TrainerProfileForm

    template_name = "trainers/create_profile.html"


    success_url = reverse_lazy(
        "trainers:profile"
    )


    def dispatch(self, request, *args, **kwargs):

        if hasattr(request.user, "trainer_profile"):
            return self.handle_no_permission()

        return super().dispatch(
            request,
            *args,
            **kwargs
        )


    def form_valid(self, form):

        form.instance.user = self.request.user

        return super().form_valid(form)



class TrainerProfileView(LoginRequiredMixin, DetailView):

    model = TrainerProfile

    template_name = "trainers/profile.html"

    context_object_name = "trainer"


    def get_object(self):

        return get_object_or_404(
            TrainerProfile,
            user=self.request.user
        )



class TrainerProfileUpdateView(LoginRequiredMixin, UpdateView):

    model = TrainerProfile

    form_class = TrainerProfileForm

    template_name = "trainers/update_profile.html"


    success_url = reverse_lazy(
        "trainers:profile"
    )


    def get_object(self):

        return get_object_or_404(
            TrainerProfile,
            user=self.request.user
        )



class TrainerMembersView(LoginRequiredMixin, ListView):

    template_name = "trainers/members.html"

    context_object_name = "members"


    def get_queryset(self):

        return TrainerAssignment.objects.filter(

            trainer__user=self.request.user,

            is_active=True

        ).select_related(

            "member",
            "member__user"

        )



class TrainerMemberDetailView(LoginRequiredMixin, DetailView):

    model = MemberProfile

    template_name = "trainers/member_detail.html"

    context_object_name = "member"


    def get_queryset(self):

        return MemberProfile.objects.filter(

            trainer_history__trainer__user=self.request.user,

            trainer_history__is_active=True

        ).distinct()