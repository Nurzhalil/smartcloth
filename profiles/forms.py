# forms.py
from django import forms
from .models import Profile

# Ваш файл forms.py

from django import forms
from .models import Profile

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['address', 'birth_date', 'bio', 'first_name', 'last_name', 'profile_picture']

    # Добавьте необходимые валидации или виджеты по желанию
    def __init__(self, *args, **kwargs):
        super(ProfileForm, self).__init__(*args, **kwargs)
        # Добавьте необходимые валидации или виджеты по желанию

