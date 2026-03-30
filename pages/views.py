from django.shortcuts import render

# ваш_проект/ваше_приложение/views.py

def home_view(request):
    return render(request, 'home/home.html')
def about_us_view(request):
    return render(request, 'home/about_us.html')
def contacts_view(request):
    return render(request, 'home/contacts.html')
