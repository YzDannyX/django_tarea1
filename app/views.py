from django.http import HttpResponse

def hello(request):
    return HttpResponse("Hello World")

def nombre(request):
    return HttpResponse("Daniel Castañeda")

