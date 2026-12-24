from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("organizer/signup/", views.organizer_signup, name="organizer_signup"),
    path(
        "organizer/login/",
        auth_views.LoginView.as_view(
            template_name="login.html",
            redirect_authenticated_user=True,
        ),
        name="organizer_login",
    ),
    path(
        "organizer/logout/",
        auth_views.LogoutView.as_view(),
        name="organizer_logout",
    ),
    path("organizer/dashboard/", views.organizer_dashboard, name="organizer_dashboard"),
    path("events/", views.event_list, name="event_list"),
    path("events/new/", views.event_create, name="event_create"),
    path("events/<slug:slug>/", views.event_detail, name="event_detail"),
    path("events/<slug:slug>/edit/", views.event_edit, name="event_edit"),
    path("events/<slug:slug>/delete/", views.event_delete, name="event_delete"),
    path("organizer/account/edit/", views.account_edit, name="account_edit"),
    path("organizer/account/delete/", views.account_delete, name="account_delete"),
]