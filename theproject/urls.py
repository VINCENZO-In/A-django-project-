"""
URL configuration for theproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from theproject import views
from django.conf import settings
from django.conf.urls.static import static
from . import views

from django.contrib.auth import views as auth_views
from django.urls import path

from django.urls import path, include
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.HomePage , name='index'),
    path('about/',views.about,name='about'),
    path('contact/',views.contact,name='contact'),
    path('404/',views.error,name='404'),
    path('feature/',views.feature,name='feature'),
    path('roadmap/',views.roadmap,name='roadmap'),
    path('service/',views.service,name='service'),
    path('token/',views.token,name='token'),
    path('faq/',views.faq,name='faq'),
    path('signupbutton/', views.signupbutton_v, name='signupbutton'),
    # path('crypto-data/', views.crypto_data, name='crypto_data'),
     path('api/', include('theproject.api_urls')), 
    path("blog/", views.blog, name="blog"),
    path("blog/<int:pk>/", views.blog_detail, name="blog_detail"),
# Login page
    path("login/", auth_views.LoginView.as_view(template_name="login.html", redirect_authenticated_user=True), name="login"),

    # Logout page
    path("logout/", auth_views.LogoutView.as_view(next_page="index"), name="logout"),
    
    # Dashboard
    path("dashboard/", views.dashboard, name="dashboard"),
    path("signup/", views.signup, name="signup"),
    # employee
    path("api/employees/", include("employee_api.urls")),

]
if settings.DEBUG:
     urlpatterns+=static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)