from django import forms
from django.contrib.auth.models import User
from locations.models import State

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    state = forms.ModelChoiceField(queryset=State.objects.all())

    class Meta:
        model = User
        fields = ['username', 'email', 'password']