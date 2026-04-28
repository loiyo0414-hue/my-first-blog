from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls), # <--- 這裡一定要是 admin.site.urls
    path('', include('blog.urls')),
]