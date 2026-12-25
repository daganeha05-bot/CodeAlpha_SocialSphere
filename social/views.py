from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Count, Exists, OuterRef
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import CommentForm, PostForm, ProfileForm, RegisterForm
from .models import Comment, Follow, Like, Post

def register_view(request):
    if request.user.is_authenticated:
        return redirect("feed")
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Welcome to SocialSphere! Your account is ready.")
            return redirect("feed")
    else:
        form = RegisterForm()
    return render(request, "social/register.html", {"form": form})

@login_required
def feed_view(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, "Your post has been published.")
            return redirect("feed")
    else:
        form = PostForm()

    user_like = Like.objects.filter(post_id=OuterRef("pk"), user=request.user)
    posts = Post.objects.select_related("author", "author__profile").prefetch_related(
        "likes", "comments__author"
    ).annotate(
        like_total=Count("likes", distinct=True),
        user_liked=Exists(user_like),
    ).all()

    suggestions = User.objects.exclude(id=request.user.id).exclude(
        id__in=request.user.following.values_list("following_id", flat=True)
    ).select_related("profile")[:5]

    return render(request, "social/feed.html", {
        "form": form,
        "posts": posts,
        "suggestions": suggestions,
    })

@login_required
@require_POST
def like_toggle(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    like, created = Like.objects.get_or_create(user=request.user, post=post)
    if not created:
        like.delete()
    return redirect(request.POST.get("next") or "feed")

@login_required
@require_POST
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.author = request.user
        comment.save()
    else:
        messages.error(request, "Please enter a comment before submitting.")
    return redirect(request.POST.get("next") or "feed")

@login_required
@require_POST
def delete_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    if comment.author_id == request.user.id or comment.post.author_id == request.user.id:
        comment.delete()
        messages.success(request, "Comment deleted.")
    else:
        messages.error(request, "You cannot delete this comment.")
    return redirect(request.POST.get("next") or "feed")

@login_required
@require_POST
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, author=request.user)
    post.delete()
    messages.success(request, "Post deleted.")
    return redirect("feed")

@login_required
def profile_view(request, username):
    profile_user = get_object_or_404(User.objects.select_related("profile"), username=username)
    posts = Post.objects.filter(author=profile_user).select_related("author").prefetch_related("likes", "comments__author")
    is_following = Follow.objects.filter(follower=request.user, following=profile_user).exists()
    return render(request, "social/profile.html", {
        "profile_user": profile_user,
        "posts": posts,
        "is_following": is_following,
        "followers_count": profile_user.followers.count(),
        "following_count": profile_user.following.count(),
    })

@login_required
def edit_profile(request):
    profile = request.user.profile
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Your profile has been updated.")
            return redirect("profile", username=request.user.username)
    else:
        form = ProfileForm(instance=profile)
    return render(request, "social/edit_profile.html", {"form": form})

@login_required
@require_POST
def follow_toggle(request, username):
    target = get_object_or_404(User, username=username)
    if target == request.user:
        messages.error(request, "You cannot follow yourself.")
    else:
        relation, created = Follow.objects.get_or_create(follower=request.user, following=target)
        if not created:
            relation.delete()
    return redirect(request.POST.get("next") or "profile", **({"username": username} if not request.POST.get("next") else {}))

@login_required
def follow_list(request, username, list_type):
    profile_user = get_object_or_404(User, username=username)
    if list_type == "followers":
        people = User.objects.filter(following__following=profile_user).select_related("profile")
        heading = f"People following {profile_user.username}"
    else:
        people = User.objects.filter(followers__follower=profile_user).select_related("profile")
        heading = f"People {profile_user.username} follows"
    return render(request, "social/follow_list.html", {"people": people, "heading": heading})
