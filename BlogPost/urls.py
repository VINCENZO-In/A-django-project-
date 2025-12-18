from django.urls import path
from . import views

urlpatterns = [
    # ... your existing urls ...
    path('blog/', views.blog, name='blog'),
    path('blog/<int:pk>/', views.blog_detail, name='blog_detail'),
]