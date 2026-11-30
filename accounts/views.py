from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import redirect, render
from .forms import SignUpForm, ProfileForm
from .models import Profile

def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST, request.FILES)
        if form.is_valid():
            with transaction.atomic():
                user = form.save()
                profile = Profile.objects.create(user=user)
                avatar = form.cleaned_data.get("avatar")
                if avatar:
                    profile.avatar = avatar
                    profile.full_clean()
                    profile.save()
            login(request, user)
            messages.success(request, "Welcome to BOOKLOOP. Your account is ready.")
            return redirect("books:book_list")
    else:
        form = SignUpForm()
    return render(request, "accounts/signup.html", {"form": form})

@login_required
def profile(request):
    profile_obj, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile_obj, user=request.user)
        if form.is_valid():
            request.user.first_name = form.cleaned_data["first_name"]
            request.user.last_name = form.cleaned_data["last_name"]
            request.user.email = form.cleaned_data["email"]
            request.user.save()
            profile_obj = form.save(commit=False)
            profile_obj.full_clean()
            profile_obj.save()
            messages.success(request, "Your profile has been updated.")
            return redirect("accounts:profile")
    else:
        form = ProfileForm(instance=profile_obj, user=request.user)
    return render(request, "accounts/profile.html", {"form": form, "profile_obj": profile_obj})
