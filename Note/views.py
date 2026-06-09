from django.shortcuts import render, HttpResponse, redirect 
from .models import Note 
from .models import Users 
# Create your views here. 
def create(request): 
    if request.method == "GET": 
        if request.session.get('useremail'):
             
            # if request.session.get('username'): 
            email_session = request.session.get('useremail') 
            user_obj = Users.objects.get(email = email_session) 
            tasks = Note.objects.filter(user = user_obj).order_by('-created_at')
            data = {'Welcome': "Hello User", 'data':tasks} 
            return render(request, 'no/note.html', data) 
        else:
            return redirect('login') 
        
    if request.method == "POST": 
        
        title = request.POST.get('title', '').strip()
        desc = request.POST.get('content', '').strip() 
        
        if not title or not desc:
        # One or both fields are empty
            return HttpResponse("Title and Content cannot be empty!")
        try: 
            useremail = request.session.get('useremail') 
            user_obj = Users.objects.get(email =useremail) 
            notess = Note.objects.create(title = title, content = desc,user= user_obj ) 
            return redirect('create_note') 
        except: 
            return HttpResponse("Something Went Wrong!")
        
def single_view(request, id): #this id is coming from urls.py
    note = Note.objects.get(id=id)
    return render(request, 'no/view.html', {'task': note})


def update_view(request):
    if request.method == "POST":
        print(request.POST)
        task_id = request.POST.get('task_id')
        title_update = request.POST.get('title_update')
        content_update = request.POST.get('content_update')
        
        task_updated_obj = Note.objects.get(id=task_id)
        task_updated_obj.title = title_update
        task_updated_obj.content = content_update
        task_updated_obj.save()
        return redirect('create_note')
    else:
        return HttpResponse("Invalid Request Method")
    
    
def delete_view(request, id):
    note = Note.objects.get(id=id)
    note.delete()
    return redirect('create_note')