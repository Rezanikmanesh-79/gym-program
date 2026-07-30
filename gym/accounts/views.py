from django.contrib.auth.views import LoginView
from django.contrib.auth import login
from django.views.generic import CreateView, DetailView
from django.urls import reverse_lazy, reverse
from django.shortcuts import redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.views.generic import TemplateView
from .forms import LoginForm, RegisterForm
from .models import User

from trainers.models import TrainerProfile
from members.models import MemberProfile



class HomeView(TemplateView):

    template_name = "accounts/home.html"

class UserLoginView(LoginView):

    form_class = LoginForm
    template_name = "accounts/login.html"
    redirect_authenticated_user = True


    def get_success_url(self):

        if self.request.user.role == User.Role.TRAINER:

            return reverse(
                "trainers:dashboard"
            )


        if self.request.user.role == User.Role.MEMBER:

            return reverse(
                "members:dashboard"
            )


        return reverse("home")




class RegisterView(CreateView):

    form_class = RegisterForm
    template_name = "accounts/register.html"
    success_url = reverse_lazy("accounts:profile")


    def form_valid(self, form):

        response = super().form_valid(form)

        user = self.object


        if user.role == User.Role.TRAINER:

            TrainerProfile.objects.create(
                user=user
            )


        elif user.role == User.Role.MEMBER:

            MemberProfile.objects.create(
                user=user
            )


        login(
            self.request,
            user
        )


        return response






class ProfileView(LoginRequiredMixin, View):

    def get(self, request):

        if request.user.role == "trainer":
            return redirect("trainers:profile")

        elif request.user.role == "member":
            return redirect("members:profile")

        return redirect("/")