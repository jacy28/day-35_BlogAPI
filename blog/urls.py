from rest_framework.routers import DefaultRouter
from .views import BlogV1ViewSet, BlogV2ViewSet
from django.urls import path, include

router_v1 = DefaultRouter()
router_v1.register('blogs', BlogV1ViewSet, basename='blog-v1')

router_v2 = DefaultRouter()
router_v2.register('blogs', BlogV2ViewSet, basename='blog-v2')

urlpatterns = [
    path('v1/', include(router_v1.urls)),
    path('v2/', include(router_v2.urls)),
]
