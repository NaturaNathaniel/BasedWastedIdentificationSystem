from django.contrib.auth import login, authenticate, logout
from django.shortcuts import render, redirect
from django.views import View

from .forms import CustomUserCreationForm
from .models import CustomUser


class RegisterView(View):
    template_name = 'users/register.html'

    def get(self, request):
        form = CustomUserCreationForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('waste_detection:upload')
        return render(request, self.template_name, {'form': form})


class ProfileView(View):
    template_name = 'users/profile.html'

    def get(self, request):
        return render(request, self.template_name)
