from django.db import models


class Contact(models.Model):
    """Stores messages submitted through the Contact Us form."""
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=254)
    # CharField instead of IntegerField: preserves leading zeros, country codes, etc.
    mobile = models.CharField(max_length=15)
    message = models.TextField()

    def __str__(self):
        return self.name


class Signup(models.Model):
    """Stores registered user credentials.
    Passwords are stored as Django-hashed strings (never plain text).
    """
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=254, unique=True)
    # CharField instead of IntegerField: preserves leading zeros, country codes, etc.
    mobile = models.CharField(max_length=15)
    # Hashed by make_password() in the view — never stored as plain text.
    password = models.CharField(max_length=128)

    def __str__(self):
        return self.name


class Package(models.Model):
    """Travel packages uploaded by the admin via the dashboard."""
    image = models.FileField(upload_to="media/")
    name = models.CharField(max_length=100)
    details = models.CharField(max_length=500)
    price = models.IntegerField()

    def __str__(self):
        return self.name


class Booking(models.Model):
    """Stores trip booking inquiries submitted through the Booking form."""
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=254)
    destination = models.CharField(max_length=200)
    people = models.CharField(max_length=10)
    arrival = models.DateField()
    leaving = models.DateField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} → {self.destination}"