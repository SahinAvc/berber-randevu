from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.validators import RegexValidator

from .models import User


class RegisterForm(UserCreationForm):
    phone = forms.CharField(
        label="Telefon",
        max_length=11,
        validators=[RegexValidator(r"^05\d{9}$", "Telefon 11 haneli olmalı ve 05 ile başlamalı.")],
    )

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "phone")