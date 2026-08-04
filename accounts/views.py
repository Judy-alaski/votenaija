from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import UserProfile
from .forms import RegisterForm

def register(request):
    form = RegisterForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        user = User.objects.create_user(
            username=form.cleaned_data['username'],
            email=form.cleaned_data['email'],
            password=form.cleaned_data['password']
        )

        profile = user.userprofile
        profile.state = form.cleaned_data['state']
        profile.save()

        return redirect('login')

    return render(request, 'core/register.html', {'form': form})

@login_required
def update_pvc(request):
    profile = request.user.userprofile

    if request.method == 'POST':
        profile.has_pvc = request.POST.get('has_pvc') == 'on'
        profile.will_vote = request.POST.get('will_vote') == 'on'
        profile.save()

        return redirect('dashboard')

    return render(request, 'accounts/update_pvc.html')    
