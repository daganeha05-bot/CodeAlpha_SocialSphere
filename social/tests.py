from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.test import TestCase
from .models import Follow, Like, Post, Profile

class SocialModelTests(TestCase):
    def setUp(self):
        self.alice = User.objects.create_user(username="alice", password="Test-pass-123")
        self.bob = User.objects.create_user(username="bob", password="Test-pass-123")
        self.post = Post.objects.create(author=self.alice, caption="Hello SocialSphere")

    def test_profile_is_created_for_new_user(self):
        self.assertTrue(Profile.objects.filter(user=self.alice).exists())

    def test_user_can_like_post_only_once(self):
        Like.objects.create(user=self.bob, post=self.post)
        Like.objects.get_or_create(user=self.bob, post=self.post)
        self.assertEqual(self.post.likes.count(), 1)

    def test_user_can_follow_another_user_only_once(self):
        Follow.objects.create(follower=self.alice, following=self.bob)
        Follow.objects.get_or_create(follower=self.alice, following=self.bob)
        self.assertEqual(Follow.objects.filter(follower=self.alice, following=self.bob).count(), 1)

    def test_user_cannot_follow_themselves(self):
        relation = Follow(follower=self.alice, following=self.alice)
        with self.assertRaises(ValidationError):
            relation.clean()
