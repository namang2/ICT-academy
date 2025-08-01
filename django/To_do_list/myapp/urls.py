from django.urls import path
from myapp.views import home,edit,delete

urlpatterns = [
    path('',home,name='home'),
    path('edit/<int:id>/', edit,name='edit'),
    path('delete/<int:id>/', delete,name='delete'),
]
