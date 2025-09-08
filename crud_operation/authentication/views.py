from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.template import loader
from .forms import StudentForm

# Create your views here.

def auth(request):
    return HttpResponse('hello world')

def register(request):
    template = loader.get_template('signup.html')
    return HttpResponse(template.render())

def registerForm(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/success/')   # make sure 'success' URL exists
    else:
        form = StudentForm()

    return render(request, "register-form.html", {"form": form})