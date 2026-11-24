
from django.http import HttpResponse


def home(request):
    return HttpResponse("Ana sehife")


def about(request):
    return HttpResponse("Haqqimizda sehifesi")


def contact(request):
    return HttpResponse("Elaqe sehifesi")
