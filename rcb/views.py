from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def capatain(request):
    return HttpResponse('<h1><marquee>King kohali is capatain or rcb</marquee></h1>')
