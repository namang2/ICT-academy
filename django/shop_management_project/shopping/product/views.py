from django.shortcuts import render,redirect,HttpResponse
from product.models import test

# Create your views here.
def product(request):
    data=test.objects.all()
    
    #handling product creation
    if request.method=='POST':
        var1=request.POST.get('p_name')
        var2=int(request.POST.get('p_price'))
        var3=int(request.POST.get('p_quantity'))
        var4=int(request.POST.get('p_discount'))
        test_instance=test(p_name=var1,p_price=var2,p_quantity=var3,p_discount=var4)
        test_instance.save()
        return redirect('product')
    return render(request,'product.html',{'data':data,})