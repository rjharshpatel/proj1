from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('ROHIT is captain ')
def vicecaptain(request):
    return HttpResponse('HARDIK is vice-captain ')