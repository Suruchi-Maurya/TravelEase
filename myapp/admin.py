from django.contrib import admin

from myapp.models import Contact, Signup, Package

# Register your models here.
admin.site.register(Contact)
admin.site.register(Signup)
admin.site.register(Package)
