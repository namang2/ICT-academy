from django.db import models
import datetime

# Create your models here.
class test(models.Model):
    title=models.CharField(max_length=100,default='untitled')
    task=models.CharField(max_length=1000,default='untitled')
    date=models.DateField(default=datetime.date.today)