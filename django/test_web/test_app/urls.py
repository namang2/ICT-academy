from django.urls import path
from test_app.views import home,about,form

urlpatterns = [
    path('',home,name='url_home'),
    path('about.html',about,name='about'),
    path('form.html',form,name='form')
]



