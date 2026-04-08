from django.db import models

# Create your models here.
class Useraccount(models.Model):
    ROLE_CHOICES = (
    ('employee','Employee'),
    ('jobseeker','Jobseeker'),
    )
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    email = models.EmailField(primary_key=True)
    phonenumber = models.IntegerField(max_length=20)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    password=models.CharField(max_length=128)
    def __str__(self):
        return self.firstname