from django.shortcuts import render,redirect
from .models import *
from datetime import datetime
from django.http import HttpResponse
# Create your views here.
def index(request):
    return render(request,'index.html')
def about(request):
    return render(request,'about.html')
def gallery(request):
    return render(request,'gallery.html')
def contact(request):
    return render(request,'contact.html')
def team(request):
    return render(request,'team.html')
def services(request):
    return render(request,'services.html')
def login(request):
    if request.method=="POST":
        email=request.POST.get("email")
        password=request.POST.get("passwd")
        x=tblregister.objects.all().filter(email=email ,password=password)
        if x.count()==1:
            request.session["picture"]=str(x[0].picture)
            request.session["name"]=str(x[0].name)
            b=x[0].batch
            if b:
                request.session["batch"]=str(x[0].batch.id)
            request.session["email"]=email
            return HttpResponse("<script>alert('You are login successfully..');location.href='/student/dashboard'</script>")
        else:
            return HttpResponse("<script>alert('Your email id or password is incorrect..');location.href='/login/'</script>")

    return render(request,'login.html')


def register(request):
    if request.method=="POST":
        Name=request.POST.get("name")
        Email=request.POST.get("email")
        Mobile=request.POST.get("mob")
        Password=request.POST.get("passwd")
        Address=request.POST.get("address")
        Picture=request.FILES["fu"]
        tblregister(name=Name,email=Email,mobile=Mobile,password=Password,address=Address,picture=Picture,regdate=datetime.now().date()).save()
        return HttpResponse("<script>alert('Yor are registered successfully');location.href='/register/'</script>")

    return render(request,'register.html')

def logout(request):
    user=request.session.get("email")
    if user:
        del request.session["email"]
        return redirect("/home/")
    return render(request,'logout.html')

def profile(request):
    return render(request,'profile.html')