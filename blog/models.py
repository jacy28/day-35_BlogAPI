from django.db import models
from django.contrib.auth.models import User

class BlogV1(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

class BlogV2(BlogV1):
    category = models.CharField(max_length=100, blank=True, null=True)
    tags = models.CharField(max_length=200, blank=True, null=True)  # comma-separated
    view_count = models.PositiveIntegerField(default=0)
