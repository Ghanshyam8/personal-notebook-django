from django.db import models

# Create your models here.
class Users(models.Model):
    username = models.CharField(max_length=155)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=155)
    