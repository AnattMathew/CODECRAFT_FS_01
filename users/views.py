from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.views import View
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView
from .forms import UserRegisterForm, UserLoginForm

# -------- HOME VIEW ADDED HERE --------
def home(request):
    return render(request, 'home.html')


class RegisterView(View):
    template_name = 'register.html'
    def get(self, request):
        form = UserRegisterForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = True  # Set False if you want email verification
            user.save()
            messages.success(request, 'Registration successful. Please log in.')
            return redirect('users:login')
        return render(request, self.template_name, {'form': form})


class LoginView(View):
    template_name = 'login.html'
    def get(self, request):
        form = UserLoginForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome {user.username}!')
            return redirect('users:dashboard')
        messages.error(request, 'Invalid credentials')
        return render(request, self.template_name, {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('/')


@method_decorator(login_required, name='dispatch')
class DashboardView(TemplateView):
    template_name = 'dashboard.html'
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['user'] = self.request.user
        return ctx
