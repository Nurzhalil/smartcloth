from django.core.checks import messages
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .forms import RegistrationForm, LoginForm
from .models import User
from django.contrib.auth import authenticate, login
from profiles.forms import ProfileForm
from profiles.models import Profile
from django.contrib.auth.decorators import login_required


def recording_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            username = form.cleaned_data['username']
            password = form.cleaned_data['password1']
            # first_name = form.cleaned_data['first_name']
            # last_name = form.cleaned_data['last_name']


            user = User.objects.create_user(username=username, email=email, password=password)
            profile = Profile.objects.create(user=user)

            return redirect('login')
    else:
        form = RegistrationForm()

    return render(request, 'registration/sign_up.html', {"form": form})



def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(username=cd['username'], password=cd['password'])
            if user is not None:
                if user.is_active:
                    login(request, user)
                    # return HttpResponse('Authenticated successfully')
                    return redirect('profile')
                else:
                    return HttpResponse('Disabled account')
            else:
                return HttpResponse('Invalid login')
    else:
        form = LoginForm()
    return render(request, 'registration/login.html', {'form': form})
# views.py
def profile (request):
    return render(request, 'account/profile.html')
def edit_profile(request):
    # Получаем текущего пользователя
    user = request.user

    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=user.profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileForm(instance=user.profile)

    return render(request, 'account/edit_profile.html', {"form": form})



