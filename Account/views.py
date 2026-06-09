from django.shortcuts import render, redirect, HttpResponse 
from .models import Users 
# from Note import * 
# Create your views here. 
def home(request): 
    return render(request, 'use/Home.html') 

def register(request): 
    if request.method == "GET": 
        return render(request, 'use/register.html') 
    else: 
        print(request.POST) 
        username = request.POST.get('username') 
        email = request.POST.get('email')
        password = request.POST.get('password') 
        User = Users.objects.create(username = username, email=email, password = password) 
        return redirect('login') 
    # return render(request, 'use/login.html') 
def login(request): 
    if request.method == "GET": 
        return render(request, 'use/login.html') 
    else: 
        print(request.POST) 
        email = request.POST.get('email') 
        password = request.POST.get('password') # email_session = request.session 
        try:
            User = Users.objects.get(email = email, password=password) 
            request.session['useremail'] = email 
            request.session['username'] = User.username # 
            # return render(request, 'use/home.html') 
            return redirect('create_note') 
        except:
            return HttpResponse("Login Failed!")

def logout(request):
    request.session.flush()
    return redirect('home')