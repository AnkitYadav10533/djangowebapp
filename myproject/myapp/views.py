from django.shortcuts import render
from rest_framework import viewsets
from .models import Blogs
from .serializers import BlogsSerializer



class BlogViewSet(viewsets.ModelViewSet):
    queryset = Blogs.objects.all()
    serializer_class = BlogsSerializer