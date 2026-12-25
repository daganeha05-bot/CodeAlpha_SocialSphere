from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path("", views.feed_view, name="feed"),
    path("register/", views.register_view, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="social/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path("profile/<str:username>/", views.profile_view, name="profile"),
    path("profile/<str:username>/<str:list_type>/", views.follow_list, name="follow_list"),
    path("follow/<str:username>/", views.follow_toggle, name="follow_toggle"),
    path("post/<int:post_id>/like/", views.like_toggle, name="like_toggle"),
    path("post/<int:post_id>/comment/", views.add_comment, name="add_comment"),
    path("post/<int:post_id>/delete/", views.delete_post, name="delete_post"),
    path("comment/<int:comment_id>/delete/", views.delete_comment, name="delete_comment"),
]
