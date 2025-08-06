from django.http import HttpResponse
from django.shortcuts import render, reverse
import os
from datetime import datetime


def home_view(request):
    template_name = 'app/home.html'

    pages = {
        'Главная страница': reverse('home'),
        'Показать текущее время': reverse('time'),
        'Показать содержимое рабочей директории': reverse('workdir')
    }


    context = {
        'pages': pages
    }
    return render(request, template_name, context)


def time_view(request):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return HttpResponse(f"Текущее время: {now}")

def workdir_view(request):
    files = os.listdir()
    response = "<h1>Содержимое рабочей директории:</h1><ul>"
    for file in files:
        response += f"<li>{file}</li>"
    response += "</ul>"
    return HttpResponse(response)
