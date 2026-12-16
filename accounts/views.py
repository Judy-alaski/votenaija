from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from accounts.models import UserProfile
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import RegistrationForm


def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()

            # Log the user in immediately after registration
            login(request, user)

            messages.success(
                request,
                "Your VoteNaija account has been created successfully.",
            )

            return redirect("core:home")

    else:
        form = RegistrationForm()

    return render(
        request,
        "accounts/register.html",
        {"form": form},
    )

def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password,
        )

        if user is not None:
            login(request, user)

            messages.success(
                request,
                "You have logged in successfully.",
            )

            return redirect("accounts:dashboard")

        messages.error(
            request,
            "Invalid username or password.",
        )

    return render(
        request,
        "accounts/login.html",
    )

@login_required
def dashboard(request):
    profile, created = UserProfile.objects.get_or_create(
        user=request.user,
        defaults={
            "role": UserProfile.Role.CITIZEN,
            "verification_status": UserProfile.VerificationStatus.PENDING,
        },
    )

    context = {
        "profile": profile,
        "user": request.user,
    }

    return render(request, "accounts/dashboard.html", context)

def user_logout(request):
    if request.method == "POST":
        logout(request)
        messages.success(request, "You have successfully logged out.")
        return redirect("core:home")

    return redirect("accounts:dashboard")