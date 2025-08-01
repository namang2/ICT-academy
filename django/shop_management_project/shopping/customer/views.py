from django.shortcuts import render,redirect,HttpResponse
from customer.models import test2

# Create your views here.
def customer(request):
    data=test2.objects.all()
    if request.method=='POST' :
        var1=request.POST.get('c_name')
        var2=int(request.POST.get('c_number'))
        var3=request.POST.get('c_email')
        var4=request.POST.get('c_address')
        test_instance=test2(c_name=var1,c_number=var2,c_email=var3,c_address=var4)
        test_instance.save()
        return redirect('customer')
    return render(request,'customer.html',{'data':data,})