from django.shortcuts import render,redirect

from .forms import CreateUserForm,LoginForm,CreateRecordFrom,UpdateRecordFrom

from django.contrib import messages

from .models import Record

from django.contrib.auth.models import auth
from django.contrib.auth import authenticate
from django.contrib.auth.decorators import login_required





# Create your views here.

def home(request):
    return render(request,"home.html")


def register(request):
    form = CreateUserForm()
    if request.method == "POST":
        form = CreateUserForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(request,'Account created sucssesful')
        return redirect('login')

    context = {'form':form}
    return render(request,'register.html',context=context)

def login(request):
    form = LoginForm
    if request.method == "POST":
        form = LoginForm(request,data=request.POST)

        if form.is_valid():
            username = request.POST.get('username')
            password = request.POST.get('password')

            user = authenticate(request,username=username,password=password)

            if user is not  None:
                auth.login(request, user)
                return redirect("dashboard")
            
            
        """if form.is_valid():
            username = form.get.User()
            password = form.get.User()
            messages.success(request, "Login succesful")
            return redirect('home')
        else:
            messages.error(request, "Invalid username, password or captcha")
    else:
        form = LoginForm()"""



    #context={"form":form}
    #return render(request,template_name="my-login.html",context=context)

    context = {'form':form}
    return render(request,'login.html',context=context)


@login_required(login_url='login')
def dashboard(request):
    record = Record.objects.all()
    context = {'record': record}
    return render(request,'dashboard.html')


# create record

def create_record(request):
    form = CreateRecordFrom()

    if request.method == 'POST':
        form = CreateUserForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(request,'Record created sucesseful')
            return redirect('dashboard')

    context ={'form': form}
    return render(request,'create-record.html',context=context)




def update_record(request,pk):
    record = Record.objects.get(id=pk)
    
    form = UpdateRecordFrom(instance=record)

    if request.method == 'POST':
        
        form = UpdateRecordFrom(request.POST,instance=record)

        if form.is_valid():

            form.save()

            messages.success(request,'Record updated sucessful')

            return redirect('dashboard')

    context ={'form': form}
    return render(request,'update-record.html',context=context)



def delete_record(request,pk):
    record = Record.objects.get(id=pk)
    
    record.delete()

    messages.success(request,'Record Delete Sucessful')

    return redirect('dashboard')


def singular_record(request,pk):
    all_records = Record.objects.get(id=pk)

    context = {"record":all_records}
    return render(request,template_name="view-record.html",context=context)



def user_logout(request):

    auth.logout(request)
    
    messages.success(request,"Logout Successfully")

    return redirect('login')
