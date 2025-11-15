import datetime
from django.db import models
from datetime import datetime

# Create your models here.

class Student(models.Model):
    name=models.CharField(max_length=10)
    age=models.IntegerField(default=18)
    email=models.EmailField()
    address=models.TextField()
    image=models.ImageField(upload_to='student_photo')
    file=models.FileField()
    date=models.DateField(default=datetime.utcnow)
    