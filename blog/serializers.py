from rest_framework import serializers
from .models import BlogV1, BlogV2

class BlogV1Serializer(serializers.ModelSerializer):
    class Meta:
        model = BlogV1
        fields = ['id', 'title', 'content', 'author', 'created_at']

class BlogV2Serializer(serializers.ModelSerializer):
    class Meta:
        model = BlogV2
        fields = ['id', 'title', 'content', 'author', 'category', 'tags', 'view_count', 'created_at']
