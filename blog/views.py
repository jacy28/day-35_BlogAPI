from rest_framework import viewsets
from .models import BlogV1, BlogV2
from .serializers import BlogV1Serializer, BlogV2Serializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.throttling import UserRateThrottle

class BlogPostThrottle(UserRateThrottle):
    rate = '5/day'

class BlogV1ViewSet(viewsets.ModelViewSet):
    queryset = BlogV1.objects.all()
    serializer_class = BlogV1Serializer
    permission_classes = [IsAuthenticated]
    throttle_classes = [BlogPostThrottle]

class BlogV2ViewSet(viewsets.ModelViewSet):
    queryset = BlogV2.objects.all()
    serializer_class = BlogV2Serializer
    permission_classes = [IsAuthenticated]
    throttle_classes = [BlogPostThrottle]
