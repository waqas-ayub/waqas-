from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views import View
from django.views.generic import ListView, TemplateView

from .forms import RoleRestrictedUserCreationForm, StyledAuthenticationForm
from .models import CustomUser, Product


def _get_dashboard_url(user: CustomUser) -> str:
    if user.is_superuser or user.role == CustomUser.Roles.ADMIN:
        return reverse('admin-dashboard')
    if user.role == CustomUser.Roles.MANAGER:
        return reverse('manager-dashboard')
    return reverse('customer-dashboard')


def signup_view(request):
    form = RoleRestrictedUserCreationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save(commit=False)
        user.role = form.cleaned_data['role']
        user.save()
        login(request, user)
        return redirect(_get_dashboard_url(user))
    return render(request, 'accounts/signup.html', {'form': form})


class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'
    authentication_form = StyledAuthenticationForm

    def form_valid(self, form):
        response = super().form_valid(form)
        return redirect(_get_dashboard_url(self.request.user))


class DashboardRouterView(LoginRequiredMixin, View):
    def get(self, request, *args, **kwargs):
        return redirect(_get_dashboard_url(request.user))


class RoleProtectedTemplateView(LoginRequiredMixin, TemplateView):
    required_role: str | None = None

    def dispatch(self, request, *args, **kwargs):
        if self.required_role == CustomUser.Roles.ADMIN:
            allowed = request.user.is_superuser or request.user.role == CustomUser.Roles.ADMIN
        else:
            allowed = self.required_role is None or request.user.role == self.required_role
        if not allowed:
            messages.warning(request, 'You are not allowed to view that dashboard.')
            return redirect(_get_dashboard_url(request.user))
        return super().dispatch(request, *args, **kwargs)


class CustomerDashboardView(RoleProtectedTemplateView):
    template_name = 'accounts/customer_dashboard.html'
    required_role = CustomUser.Roles.CUSTOMER


class ManagerDashboardView(RoleProtectedTemplateView):
    template_name = 'accounts/manager_dashboard.html'
    required_role = CustomUser.Roles.MANAGER


class AdminDashboardView(RoleProtectedTemplateView):
    template_name = 'accounts/admin_dashboard.html'
    required_role = CustomUser.Roles.ADMIN


class ProductListView(LoginRequiredMixin, ListView):
    template_name = 'accounts/product_list.html'
    model = Product
    context_object_name = 'products'

# Create your views here.
