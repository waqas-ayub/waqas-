from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import CustomUser


class RoleRestrictedUserCreationForm(UserCreationForm):
    role = forms.ChoiceField(
        choices=[
            (CustomUser.Roles.CUSTOMER, 'Customer'),
            (CustomUser.Roles.MANAGER, 'Manager'),
        ],
        widget=forms.Select(attrs={'class': 'form-select'}),
    )

    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = ('username', 'email', 'role')


class StyledAuthenticationForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}))

