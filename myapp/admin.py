from django.contrib import admin
from myapp.models import Contact, Signup, Package, Booking

# Register all models so they're manageable from Django Admin
admin.site.register(Contact)
admin.site.register(Signup)
admin.site.register(Package)
admin.site.register(Booking)
