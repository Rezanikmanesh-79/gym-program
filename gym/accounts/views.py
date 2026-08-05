from django.contrib.auth.views import LoginView
from django.views.generic import CreateView, TemplateView
from django.urls import reverse_lazy, reverse
from django.shortcuts import redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.utils.http import urlsafe_base64_decode
from django.utils.encoding import force_str
from .tokens import account_activation_token
from .forms import LoginForm, RegisterForm
from .models import User
from .tasks import send_activation_email_task
from trainers.models import TrainerProfile
from members.models import MemberProfile
from django.contrib.auth.views import PasswordResetView
from django.conf import settings


class CustomPasswordResetView(PasswordResetView):

    def form_valid(self, form):
        opts = {
            "use_https": self.request.is_secure(),
            "token_generator": self.token_generator,
            "from_email": self.from_email,
            "email_template_name": self.email_template_name,
            "subject_template_name": self.subject_template_name,
            "request": self.request,
            "domain_override": f"{settings.DOMAIN}:{settings.PORT}",
        }

        form.save(**opts)

        return super().form_valid(form)
    
class HomeView(TemplateView):
    template_name = "accounts/home.html"


class VerifyNoticeView(TemplateView):
    template_name = "accounts/verify_notice.html"


class UserLoginView(LoginView):

    form_class = LoginForm
    template_name = "accounts/login.html"
    redirect_authenticated_user = True


    def form_valid(self, form):

        user = form.get_user()

        if not user.is_verified:
            return redirect(
                "accounts:verify_notice"
            )

        return super().form_valid(form)


    def get_success_url(self):

        if self.request.user.role == User.Role.TRAINER:
            return reverse(
                "trainers:dashboard"
            )


        if self.request.user.role == User.Role.MEMBER:
            return reverse(
                "members:dashboard"
            )


        return reverse(
            "accounts:home"
        )

    def get_success_url(self):

        if self.request.user.role == User.Role.TRAINER:

            return reverse(
                "trainers:dashboard"
            )


        if self.request.user.role == User.Role.MEMBER:

            return reverse(
                "members:dashboard"
            )


        return reverse(
            "accounts:home"
        )



class RegisterView(CreateView):

    form_class = RegisterForm
    template_name = "accounts/register.html"

    success_url = reverse_lazy(
        "accounts:verify_notice"
    )


    def form_valid(self, form):

        response = super().form_valid(form)

        user = self.object


        # کاربر ساخته می‌شود ولی تایید ایمیل ندارد
        user.is_active = True
        user.is_verified = False
        user.save()


        # ساخت پروفایل بر اساس نقش

        if user.role == User.Role.TRAINER:

            TrainerProfile.objects.create(
                user=user
            )


        elif user.role == User.Role.MEMBER:

            MemberProfile.objects.create(
                user=user
            )


        # ارسال ایمیل با Celery

        send_activation_email_task.delay(
            user.id
        )


        return response



class ProfileView(LoginRequiredMixin, View):


    def get(self, request):

        if request.user.role == User.Role.TRAINER:

            return redirect(
                "trainers:profile"
            )


        elif request.user.role == User.Role.MEMBER:

            return redirect(
                "members:profile"
            )


        return redirect(
            "accounts:home"
        )



def activate(request, uid, token):

    try:

        uid = force_str(
            urlsafe_base64_decode(uid)
        )


        user = User.objects.get(
            pk=uid
        )


    except (
        TypeError,
        ValueError,
        OverflowError,
        User.DoesNotExist
    ):

        user = None



    if user and account_activation_token.check_token(
        user,
        token
    ):

        user.is_verified = True
        user.is_active = True

        user.save(
            update_fields=[
                "is_verified",
                "is_active"
            ]
        )


        return redirect(
            "accounts:login"
        )


    return redirect(
        "accounts:home"
    )