from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .forms import OrganizerSignUpForm, EventForm, OrganizerProfileForm
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .models import Event
from django.http import HttpResponseNotAllowed


def home(request):
    return render(request, "home.html")


def organizer_signup(request):
    if request.user.is_authenticated:
        return redirect("organizer_dashboard")

    if request.method == "POST":
        form = OrganizerSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("organizer_dashboard")
    else:
        form = OrganizerSignUpForm()

    return render(request, "organizer/signup.html", {"form": form})


@login_required
def organizer_dashboard(request):
    organizer = getattr(request.user, "organizer", None)
    return render(request, "organizer/dashboard.html", {"organizer": organizer})


def event_list(request):
    events = Event.objects.filter(is_published=True).select_related("organizer")
    return render(request, "event_list.html", {"events": events})


def event_detail(request, slug):
    event = get_object_or_404(
        Event.objects.select_related("organizer"),
        slug=slug,
        is_published=True,
    )
    return render(request, "event_detail.html", {"event": event})


@login_required
def event_create(request):
    organizer = getattr(request.user, "organizer", None)
    if organizer is None:
        messages.error(request, "Create an organizer profile before posting events.")
        return redirect("organizer_dashboard")

    if request.method == "POST":
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            event = form.save(commit=False)
            event.organizer = organizer
            event.save()
            return redirect("event_detail", slug=event.slug)
    else:
        form = EventForm()

    return render(request, "organizer/event_form.html", {"form": form})

@login_required
def event_edit(request, slug):
    organizer = getattr(request.user, "organizer", None)
    if organizer is None:
        messages.error(request, "Create an organizer profile before editing events.")
        return redirect("organizer_dashboard")

    event = get_object_or_404(Event, slug=slug, organizer=organizer)

    if request.method == "POST":
        form = EventForm(request.POST, request.FILES, instance=event)
        if form.is_valid():
            form.save()
            messages.success(request, "Event updated.")
            return redirect("event_detail", slug=event.slug)
    else:
        form = EventForm(instance=event)

    return render(
        request,
        "event_form.html",
        {"form": form, "event": event, "is_edit": True},
    )


from django.contrib.auth.decorators import login_required
from django.http import HttpResponseNotAllowed
from django.shortcuts import get_object_or_404, redirect


@login_required
def event_delete(request, slug):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    organizer = getattr(request.user, "organizer", None)
    if organizer is None:
        messages.error(request, "Create an organizer profile before deleting events.")
        return redirect("organizer_dashboard")

    event = get_object_or_404(Event, slug=slug, organizer=organizer)
    title = event.title
    event.delete()
    messages.success(request, f'Deleted "{title}".')
    return redirect("organizer_dashboard")


@login_required
def account_edit(request):
    organizer = getattr(request.user, "organizer", None)
    if organizer is None:
        messages.error(request, "No organizer profile is linked to this account.")
        return redirect("organizer_dashboard")

    if request.method == "POST":
        form = OrganizerProfileForm(
            request.POST,
            request.FILES,
            instance=organizer,
            user=request.user,
        )
        if form.is_valid():
            form.save()
            messages.success(request, "Account updated.")
            return redirect("organizer_dashboard")
    else:
        form = OrganizerProfileForm(instance=organizer, user=request.user)

    return render(request, "account_edit.html", {"form": form, "organizer": organizer})


@login_required
def account_delete(request):
    if request.method == "POST":
        user = request.user
        logout(request)
        user.delete()
        messages.success(request, "Your account and all associated events have been deleted.")
        return redirect("home")

    return render(request, "account_confirm_delete.html")