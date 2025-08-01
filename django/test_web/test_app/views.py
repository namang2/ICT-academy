from django.shortcuts import render,HttpResponse,redirect
from test_app.models import test

# Create your views here.
def home(request):
    return render(request,'home.html')

def about(request):
    return render(request,'about.html')

def form(request):
    data=test.objects.all() #getting all the data from the table to django
    if(request.method=='POST'):
        var1=request.POST.get('name')
        var2=request.POST.get('number')
        
        test_instance=test(name=var1,number=var2)
        test_instance.save()
        return redirect('form')
    return render(request,'form.html',{'data':data,})