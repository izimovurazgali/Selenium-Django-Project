from django.shortcuts import render
import hashlib
# Create your views here.
def registration(request):
    if (request.method == "GET"):
        return render(request, "registration.html")

def login(request):
    if (request.method == "GET"):
        return render(request, "login.html")
    