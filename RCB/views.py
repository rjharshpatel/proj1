from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<H1>KOHLI is captain </H1>')
def vicecaptain(request):
    return HttpResponse('<H1> ABD is vice-captain </H1>')