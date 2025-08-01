from django.db import models

# Create your models here.
class test2(models.Model):
    c_name=models.CharField(max_length=100)
    c_number=models.IntegerField()
    c_email=models.CharField(max_length=100)
    c_address=models.CharField(max_length=100)