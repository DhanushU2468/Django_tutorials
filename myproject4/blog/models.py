from django.db import models

class Student(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    email=models.EmailField(unique=True)
    date=models.DateField(auto_now_add=True)
    
# Create your models here.
