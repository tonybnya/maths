"""
Script Name : views
Description : Authentication views for login, signup, and logout
Author      : @tonybnya
"""

from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView, View
from django.contrib.auth import logout
from django.http import HttpResponseRedirect
from django.contrib.auth.models import User
from .forms import CustomUserCreationForm, CustomAuthenticationForm


class CustomLoginView(LoginView):
    """Custom login view with modern template."""

    template_name = "accounts/login.html"
    redirect_authenticated_user = True
    form_class = CustomAuthenticationForm

    def get_success_url(self):
        return reverse_lazy("mathematics:dashboard")


class SignUpView(CreateView):
    """User signup view."""

    template_name = "accounts/signup.html"
    form_class = CustomUserCreationForm
    success_url = reverse_lazy("accounts:login")

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "Account created successfully! Please log in.")
        return response


class CustomLogoutView(View):
    """Custom logout view that handles both GET and POST requests."""

    def get(self, request, *args, **kwargs):
        """Handle GET requests for logout."""
        logout(request)
        messages.success(request, "You have been logged out successfully.")
        return HttpResponseRedirect(reverse_lazy("accounts:login"))

    def post(self, request, *args, **kwargs):
        """Handle POST requests for logout."""
        logout(request)
        messages.success(request, "You have been logged out successfully.")
        return HttpResponseRedirect(reverse_lazy("accounts:login"))
