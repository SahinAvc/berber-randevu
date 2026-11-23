from django import forms

from .models import phone_validator

class BookingForm(forms.Form):
    customer_name = forms.CharField(label="Ad Soyad", max_length=100)
    customer_phone = forms.CharField(label="Telefon", max_length=11, validators=[phone_validator])
