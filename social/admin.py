from django.contrib import admin
from .models import Comment, Follow, Like, Post, Profile

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user",)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("author", "created_at")
    list_filter = ("created_at",)
    search_fields = ("author__username", "caption")

admin.site.register(Like)
admin.site.register(Comment)
admin.site.register(Follow)
