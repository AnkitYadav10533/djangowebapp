from django.urls import path,include
from rest_framework import routers

from .views import BlogViewSet





router=routers.DefaultRouter()
router.register(r'blogs',viewset=BlogViewSet)


urlpatterns = [
    path('',include(router.urls))
]