from django.shortcuts import render
from .models import Student

# Create your views here.
def home(request):
    stu=Student.objects.all()
    print(stu)
    # return render(request,'home.html',{'data':stu.values()})
    return render(request,'new.html',{'data':stu})
def delete(request,pk):
    data=Student.objects.get(id=pk)
    data.delete()
    stu=Student.objects.all()
    return render(request,'new.html',{'data':stu})

def edit(request,pk):
    data=Student.objects.get(id=pk)
    stu=Student.objects.all()
    return render(request,'new.html',{'data':stu,'data1':data})
def updatedat(request,pk):
    if request.method=="POST":
        x=Student.objects.get(id=pk)
        p=request.POST.get('name')
        q=request.POST.get('email')
        r=request.POST.get('contact')
        s=request.POST.get('city')
        x.stu_name=p
        x.stu_email=q
        x.stu_contact=r
        x.stu_city=s
        x.save()
        stu=Student.objects.all()
        return render(request,'new.html',{'data':stu})