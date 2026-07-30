from django.views.generic import (
    CreateView,
    DetailView,
    UpdateView,
    TemplateView,
    ListView,
)

from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.shortcuts import redirect, get_object_or_404
from django.views import View

from .models import MemberProfile
from .forms import MemberProfileForm

from trainers.models import TrainerProfile, TrainerAssignment



class MemberDashboardView(LoginRequiredMixin, TemplateView):

    template_name = "members/dashboard.html"


    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)


        member_profile = getattr(
            self.request.user,
            "member_profile",
            None
        )


        if member_profile:

            context["trainer_assignment"] = (
                member_profile
                .trainer_history
                .filter(is_active=True)
                .first()
            )

        else:

            context["trainer_assignment"] = None


        return context
class MemberProfileCreateView(LoginRequiredMixin, CreateView):

    model = MemberProfile
    form_class = MemberProfileForm
    template_name = "members/create_profile.html"

    success_url = reverse_lazy(
        "members:profile"
    )


    def form_valid(self, form):

        form.instance.user = self.request.user

        return super().form_valid(form)



class MemberProfileView(LoginRequiredMixin, DetailView):

    model = MemberProfile
    template_name = "members/profile.html"
    context_object_name = "member"


    def get_object(self):

        return self.request.user.member_profile



class MemberProfileUpdateView(LoginRequiredMixin, UpdateView):

    model = MemberProfile
    form_class = MemberProfileForm
    template_name = "members/update_profile.html"

    success_url = reverse_lazy(
        "members:profile"
    )


    def get_object(self):

        return self.request.user.member_profile



class SelectTrainerView(LoginRequiredMixin, ListView):

    model = TrainerProfile
    template_name = "members/select_trainer.html"
    context_object_name = "trainers"


    def get_queryset(self):

        return TrainerProfile.objects.all()



class AssignTrainerView(LoginRequiredMixin, View):

    def post(self, request):

        trainer_id = request.POST.get("trainer_id")


        trainer = get_object_or_404(
            TrainerProfile,
            id=trainer_id
        )


        member = get_object_or_404(
            MemberProfile,
            user=request.user
        )


        TrainerAssignment.objects.filter(
            member=member,
            is_active=True
        ).update(
            is_active=False
        )


        TrainerAssignment.objects.create(
            member=member,
            trainer=trainer,
            is_active=True
        )


        return redirect(
            "members:dashboard"
        )