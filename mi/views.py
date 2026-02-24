from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1><marquee> Dhiraj is new captain of Mi</marquee></h1>')

def viceCaptain(request):
    return HttpResponse('<h1><marquee direction=right> Gowthami is new viceCaptain </marquee></h1>')