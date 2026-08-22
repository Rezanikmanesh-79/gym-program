from django.shortcuts import get_object_or_404


class TrainerOwnedQuerysetMixin:
    """
    برای Update/Delete/Detail: کوئری‌ست رو محدود می‌کنه به آبجکت‌هایی
    که (مستقیم یا از طریق زنجیره‌ی والد) متعلق به مربی لاگین‌کرده باشن.
    اگه مالک نباشه یا اصلاً وجود نداشته باشه، هر دو حالت 404 می‌دن —
    یعنی رفتار یکسان و قابل پیش‌بینی، و اطلاعاتی درباره‌ی وجود
    آبجکت به کسی که بهش دسترسی نداره لو نمی‌ره.

    owner_lookup_field رو توی هر ویو ست کن، مثلاً:
    "trainer", "plan__trainer", "workout_day__plan__trainer"
    """

    owner_lookup_field = "trainer"

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.filter(**{self.owner_lookup_field: self.request.user})


class TrainerOwnedParentMixin:
    """
    برای CreateView هایی که به یه آبجکت والد وصل می‌شن (پلن، روز، ...).
    توی dispatch والد رو می‌گیره و چک می‌کنه مال همین مربیه؛ اگه نبود
    یا وجود نداشت 404 می‌ده. والد رو روی self.<parent_attr> ذخیره
    می‌کنه تا توی form_valid و get_success_url در دسترس باشه.
    """

    parent_model = None
    parent_lookup_kwarg = None
    parent_owner_field = "trainer"
    parent_attr = "parent_object"

    def dispatch(self, request, *args, **kwargs):

        parent = get_object_or_404(
            self.parent_model,
            id=kwargs[self.parent_lookup_kwarg],
            **{self.parent_owner_field: request.user}
        )

        setattr(self, self.parent_attr, parent)

        return super().dispatch(request, *args, **kwargs)