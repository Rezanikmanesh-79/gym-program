# tickets/urls.py
from django.urls import path
from . import views

app_name = "tickets"

urlpatterns = [
    # لیست تیکت‌ها
    path("", views.ticket_list, name="list"),

    # ایجاد تیکت جدید
    path("create/", views.ticket_create, name="create"),

    # جزئیات تیکت
    path("<int:pk>/", views.ticket_detail, name="detail"),
]
