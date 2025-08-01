from django.db import models
from product.models import test as product
from customer.models import test2 as customer 
import datetime

# Create your models here.
class bill(models.Model):  # Consider renaming to "Order" for clarity
    customer = models.ForeignKey(customer, on_delete=models.CASCADE)
    date=models.DateField(default=datetime.date.today)
    total_amount=models.FloatField(default=0.0)
    
class billitem(models.Model):
    bill=models.ForeignKey(bill,on_delete=models.CASCADE)
    product=models.ForeignKey(product,on_delete=models.CASCADE)
    quantity=models.IntegerField()
    

