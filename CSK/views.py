from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('DHONI is captain ')
def vicecaptain(request):
    return HttpResponse('RAINA is vice-captain ')