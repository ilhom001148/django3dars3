from django.shortcuts import render, redirect
from django.template.context_processors import request
from django.template.defaultfilters import title

from .models import Phone

def index(request):
    data=Phone.objects.all()
    context={
        'telefonlar':data,
    }
    return render(request,'index.html',context)


def detail(request,id):
    phone=Phone.objects.get(id=id)
    print(phone)
    return render(request,'detail.html',{'phone':phone})


def create(request):
    if request.method=='POST':
        title=request.POST['title']
        price=request.POST['price']
        color=request.POST['color']
        storage=request.POST['storage']
        ram=request.POST['ram']
        desc=request.POST['desc']

        phone=Phone.objects.create(
            title=title,
            price=price,
            color=color,
            storage=storage,
            ram=ram,
            desc=desc
        )
        phone.save()
        return redirect('index')
    return render(request,'create.html')



def update(request,id):
    phone=Phone.objects.get(id=id)

    if request.method=='POST':
        phone.title=request.POST['title']
        phone.price=request.POST['price']
        phone.color=request.POST['color']
        phone.storage=request.POST['storage']
        phone.ram=request.POST['ram']
        phone.desc=request.POST['desc']

        phone.save()
        return redirect('index')
    return render(request,'update.html',{'phone':phone})


def delete(request,id):
    phone=Phone.objects.get(id=id)
    phone.delete()
    return redirect('index')





























