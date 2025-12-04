from django.http import HttpResponse
from django.shortcuts import render
from django.template import loader
from .forms import SignupForm


def signup_view(request):
    form = SignupForm()
    if request.method == 'POST':
        form = SignupForm(request.POST)

        if form.is_valid():
            user= form.save()
            user.save()

    return render(request,"signup.html",{'form':form})
