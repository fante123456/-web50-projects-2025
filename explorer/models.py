from django.db import models
from django.contrib.auth.models import User

class Article(models.Model):
    CATEGORY_CHOICES = [
        ("Culture",  "Culture"),
        ("Nature",   "Nature"),
        ("People",   "People"),
        ("Language", "Language"),
        ("Foods",    "Foods"),
        ("Sport",    "Sport"),
        ("Fashion",  "Fashion"),
    ]
    CONTENT_TYPE_CHOICES = [
        ("text",    "Text"),
        ("gallery", "Gallery"),
        ("video",   "Video"),
    ]

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    content_type = models.CharField(max_length=10, choices=CONTENT_TYPE_CHOICES)
    content = models.TextField(blank=True, null=True)
    video_url = models.URLField(blank=True, null=True)
    gallery_data = models.JSONField(blank=True, null=True)
    published_at = models.DateTimeField(auto_now_add=True)
    author_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.title} ({self.category})"


class Comment(models.Model):
    PAGE_CHOICES = [
        ("Culture",  "Culture"),
        ("Nature",   "Nature"),
        ("People",   "People"),
        ("Language", "Language"),
        ("Foods",    "Foods"),
        ("Sport",    "Sport"),
        ("Fashion",  "Fashion"),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    page = models.CharField(max_length=10, choices=PAGE_CHOICES)
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} on {self.page} at {self.timestamp}"


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)  

    def __str__(self):
        return f"Profile: {self.user.username}"
