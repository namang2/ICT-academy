from django.shortcuts import render,redirect,HttpResponse
from myapp.models import test

# Create your views here.
def home(request):
    data=test.objects.all() #getting all the data from the table to django
    if(request.method=='POST'):
        var1=request.POST.get('title')
        var2=request.POST.get('task')
        var3=request.POST.get('date')
        
        test_instance=test(title=var1,task=var2,date=var3)
        test_instance.save()
        return redirect('home')
    return render(request,'home.html',{'data':data,})


def edit(request,id):
    data=test.objects.get(id=id)  #we are getting the value by the id 
    if(request.method=='POST'):
        var1=request.POST.get('title')
        var2=request.POST.get('task')
        var3=request.POST.get('date')
        
        data.title=var1
        data.task=var2
        data.date=var3
        data.save()
        
        return redirect('home')
    return render(request,'edit.html',{'data':data,})
    
def delete(request,id):
    data=test.objects.get(id=id)
    data.delete()
    return redirect('home')