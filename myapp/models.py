from django.db import models

# Create your models here.
class Contact(models.Model):
    name=models.CharField(max_length=15)
    email=models.EmailField(max_length=15)
    mobile=models.IntegerField(max_length=15)
    message=models.TextField()
    def __str__(self):
        return self.name
class Signup(models.Model):
    name=models.CharField(max_length=15)
    email=models.EmailField(max_length=15)
    mobile=models.IntegerField(max_length=15)
    password=models.CharField(max_length=15)
    def __str__(self):
        return self.name

class Package(models.Model):
    image=models.FileField(upload_to="media/")
    name=models.CharField(max_length=15)
    details=models.CharField(max_length=100)
    price=models.IntegerField()
    def __str__(self):
        return self.name