from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.http import require_POST
from .models import Note
from django.db import connection
#Fix flaw 3:from django.contrib.auth.password_validation import validate_password
#Fix flaw 3:from django.core.exceptions import ValidationError
#FIX flaw 4: import logging


def home(request):
    query = request.GET.get("q", "")
    notes = []
#FLAW 2 SQL injection:
# This code allows sql injections.  
    if query:
        with connection.cursor()as cursor:
            sql = f"SELECT * FROM main_note WHERE title LIKE '%{query}%'" 
            cursor.execute(sql)
            rows = cursor.fetchall() 

            for row in rows: 
                notes.append({ 
                    "id": row[0],
                    "title": row[1],
                    "content": row[2], })
       #FIX: we use safe Django ORM filter wich prevents SQL injections and check who has logged in
       #so it returns only their own notes: 
       #if query and request.user.is_authenticated:
        #notes = Note.objects.filter(
             #owner=request.user,
            #title__icontains=query)

    return render(request, "home.html", {
        "notes": notes,
        "query": query 
    })

#Registration function
#Flaw 3: Identification and Authentication Failures
#This allows users to use short and unsafe passwords like 123 or salasana
#Password length should be atleast 8 characters. 
def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        password_confirm = request.POST.get("password_confirm")
        
        if password != password_confirm:
            return render(request, "register.html", {"error": "Passwords do not match"})
        
        if User.objects.filter(username=username).exists():
            return render(request, "register.html", {"error": "Username already exists"})
        #FIX: we check with django password validator if the password is strong enough 
        #try:
        #    validate_password(password)
        #except ValidationError as e:
        #   return render(request, "register.html", {
        #       "error": e.messages  # näyttää kaikki virheet
        #   })

        
        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect("home")
    
    return render(request, "register.html")

# Login function
# Flaw 4: A09:2021 – Security Logging and Monitoring Failures
# This code does not log or monitor failed login attempts.
# As a result, suspicious activity (such as repeated failed logins) goes unnoticed.
# The system provides no visibility into potential attacks.
# FIX: Add logging to monitor login attempts.
# This allows administrators to detect suspicious behavior.
#  (Additionally, tools like Django Axes can be used to detect and prevent possible attacks)
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        
        user = authenticate(request, username=username, password=password)
        #logger=logging.getLogger(__name__)
        if user is not None:
            #logger.info(f"User {username} logged in")
            login(request, user)
            return redirect("home")
        else:
           # logger.warning(f"Failed login attempt for {username}")
            return render(request, "login.html", {"error": "Invalid credentials"})
    
    return render(request, "login.html")


#Logout function
def logout_view(request):
    logout(request)
    return redirect("home")


@login_required(login_url="login")
def notes_view(request):
    notes = Note.objects.filter(owner=request.user)
    return render(request, "notes.html", {"notes": notes})


#adding a note
@login_required(login_url="login")
def add_note(request):

    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")
        
        if title and content:
            Note.objects.create(title=title, content=content, owner=request.user)
            return redirect("notes")
    
    return render(request, "add_note.html")


#deleting note
@login_required(login_url="login")
def delete_note(request, note_id):
    try:
        note = Note.objects.get(id=note_id, owner=request.user)
        note.delete()
    except Note.DoesNotExist:
        pass
    
    return redirect("notes")


#Flaw 1: Broken Access Control
#This flaw allows all users to get into the page that should only be visible for admins
@login_required(login_url ="login")
def admin_panel(request):
    notes= Note.objects.all()
     # FIX 1: Only allow admin users
     # if not request.user.is_staff:
        #from django.http import HttpResponseForbidden
        #return HttpResponseForbidden("Access denied")
    return render(request, "admin_panel.html",{"notes":notes})
