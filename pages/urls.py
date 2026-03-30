# ваш_проект/ваше_приложение/urls.py
from django.urls import path
from .views import home_view
from .views import about_us_view
from .views import contacts_view

urlpatterns = [
    path('', home_view, name='home'),
    path('about_us/', about_us_view, name='about_us'),
    path('contacts/', contacts_view, name='contacts'),
    # Добавьте другие URL-пути по мере необходимости
]
