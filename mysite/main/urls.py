from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("notes/", views.notes_view, name="notes"),
    path("add_note/", views.add_note, name="add_note"),
    path("delete_note/<int:note_id>/", views.delete_note, name="delete_note"),
    path("admin-panel/", views.admin_panel, name="admin_panel"),
    #path("home/", views.home, name="home"),
]