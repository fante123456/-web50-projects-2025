from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.index, name="home"),
    path("culture/", views.culture_view, name="culture"),
    path("nature/", views.nature_view, name="nature"),
    path("people/", views.people_view, name="people"),
    path("language/", views.language_view, name="language"),
    path("foods/", views.foods_view, name="foods"),
    path("sport/", views.sport_view, name="sport"),
    path("fashion/", views.fashion_view, name="fashion"),
    path("projects/", views.projects, name="projects"),
    path("contact/", views.contact_view, name="contact"),
    path("profile/", views.profile_view, name="profile"),
    path("article/<int:id>/", views.article_detail, name="article_detail"),
    path("register/", views.register, name="register"),

    path("accounts/login/", auth_views.LoginView.as_view(template_name="accounts/login.html"), name="login"),
    path("accounts/logout/", auth_views.LogoutView.as_view(template_name="registration/logged_out.html"), name="logout"),
    path("accounts/password_change/", auth_views.PasswordChangeView.as_view(template_name="registration/password_change.html"), name="password_change"),
    path("accounts/password_change/done/", auth_views.PasswordChangeDoneView.as_view(template_name="registration/password_change_done.html"), name="password_change_done"),
]
