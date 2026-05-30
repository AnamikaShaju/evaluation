from django.db import models

# Create your models here.
class student_manage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    joined_date = models.DateTimeField(auto_now_add=True)