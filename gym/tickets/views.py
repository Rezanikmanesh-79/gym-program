# tickets/views.py
from django.shortcuts import render, get_object_or_404,redirect
from django.contrib.auth.decorators import login_required
from .models import Ticket
from .permissions import can_view_ticket
from .forms import TicketCreateForm
from .services import create_ticket



@login_required
def ticket_list(request):
    tickets = Ticket.objects.filter(creator=request.user)
    return render(request, "tickets/list.html", {"tickets": tickets})


@login_required
def ticket_detail(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)

    if not can_view_ticket(request.user, ticket):
        raise PermissionError

    return render(request, "tickets/detail.html", {"ticket": ticket})

@login_required
def ticket_create(request):
    if request.method == "POST":
        form = TicketCreateForm(request.POST)
        if form.is_valid():
            create_ticket(
                user=request.user,
                title=form.cleaned_data["title"],
                description=form.cleaned_data["description"],
                category=form.cleaned_data["category"],
                priority=form.cleaned_data["priority"],
            )
            return redirect("tickets:list")
    else:
        form = TicketCreateForm()

    return render(request, "tickets/create.html", {"form": form})
