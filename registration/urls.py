
from django.urls import path
from . import views


urlpatterns = [
    path('sign_up', view=views.recording_view, name='sign_up'),
    path('login', view=views.user_login, name='login'),
    path('edit_profile', view=views.edit_profile, name='edit_profile'),
    path('profile', view=views.profile, name='profile'),
]