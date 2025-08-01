from django.urls import path
from product.views import product
from customer.views import customer
from bill.views import create_bill

urlpatterns = [
    path('', product,name='product'),
    path('/customer',customer,name='customer'),
    path('/bill',create_bill,name='bill'),
]
