from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm ,AuthenticationForm
from django.contrib.auth import login , logout
from django.http import HttpResponseNotAllowed
# Create your views here.
def signup(request):
    if request.method == "POST":
        form =UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else :
        form=UserCreationForm()
    return render(request, "accounts/signup.html", {"form": form})
def login_view(request):
    if request.method == "POST":
        form =AuthenticationForm(request,request.POST)
        if form.is_valid():
            user= form.get_user()
            login(request,user=user)
            return redirect ("application_list")
    else :
        form=AuthenticationForm()
    return render(request, "accounts/login.html", {"form": form})
def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect ("login")
    else:
        return HttpResponseNotAllowed(["POST"])
        