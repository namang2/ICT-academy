from django.urls import path

from product.views import product
from customer.views import customer

urlpatterns = [
    path('', customer,name='customer'),
]
