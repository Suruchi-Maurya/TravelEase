"""
URL configuration for myproject project.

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
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from myapp import views
from myproject import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index),
    path('about/', views.about),
    path('book/', views.book),
    path('package/', views.package),
    path('gallery/', views.gallery),
    path('services/', views.services),
    path('contact/', views.contact),
    path('contactcode/', views.contactcode),
    path('signup/', views.signup),
    path('signupcode/', views.signupcode),
    path('loginn/', views.loginn),
    path('dashboard/', views.dashboard),
    path('logincode/', views.logincode),
    path('addpackage/', views.addpackage),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)



