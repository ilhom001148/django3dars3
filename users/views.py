from django.shortcuts import render, redirect
from.models import CustomUser
from django.views import View
from django.contrib.auth import authenticate,login,logout

class RegisterView(View):
    def get(self,request):
        return render(request,'auth/register.html')


    def post(self,request):
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')

        if CustomUser.objects.filter(username=username).exists():
            return render(request,'auth/register.html',{'error':'bu esername band'})

        if password != confirm_password:
            return render(request,'auth/register.html',{'error':'parollar mos emas'})


        user=CustomUser.objects.create(
            username=username,
            email=email,

        )
        user.set_password(password)
        user.save()
        return redirect('login')

class LoginView(View):
    def get(self,request):
        return render(request,'auth/login.html')

    def post(self,request):
        username=request.POST['username']
        password=request.POST['password']

        user=authenticate(request,username=username,password=password)
        print(user)

        if user is None:
            return render(request,'auth/login.html',{'error':'username yoki parol notogri kiritildi'})

        if user:
            login(request,user)
        return redirect('index')

def logout_(request):
    logout(request)
    return redirect('login')


























