from django.contrib.auth.views import LogoutView
from django.urls import path

from .views import (
    AdminDashboardView,
    CustomerDashboardView,
    CustomLoginView,
    DashboardRouterView,
    ManagerDashboardView,
    signup_view,
)

urlpatterns = [
    path('', CustomLoginView.as_view(), name='home'),
    path('signup/', signup_view, name='signup'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('dashboard/', DashboardRouterView.as_view(), name='dashboard-router'),
    path('dashboard/customer/', CustomerDashboardView.as_view(), name='customer-dashboard'),
    path('dashboard/manager/', ManagerDashboardView.as_view(), name='manager-dashboard'),
    path('dashboard/admin/', AdminDashboardView.as_view(), name='admin-dashboard'),
]

