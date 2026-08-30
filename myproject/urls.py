"""
URL configuration for myproject project.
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
    path('bookingcode/', views.bookingcode),
    path('package/', views.package),
    path('gallery/', views.gallery),
    path('services/', views.services),
    path('contact/', views.contact),
    path('contactcode/', views.contactcode),
    path('signup/', views.signup),
    path('signupcode/', views.signupcode),
    path('loginn/', views.loginn),
    path('logincode/', views.logincode),
    path('logout/', views.logout),
    path('dashboard/', views.dashboard),
    path('addpackage/', views.addpackage),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
