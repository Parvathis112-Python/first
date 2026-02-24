from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1> MS Dhoni is captain of csk</h1>')

def viceCaptain(request):
    return HttpResponse('<h1><marquee> suresh is vice captain of csk</marquee></h1>')
