from django.urls import path
from . import api_views

urlpatterns = [
    path('crypto/', api_views.crypto_api, name='crypto_api'),
]
