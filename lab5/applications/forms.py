
from django import forms
from django.contrib.auth.models import User
from .models import Application

# 1. FORM: İstifadəçi qeydiyyatı
class RegistrationForm(forms.Form):
    first_name = forms.CharField(max_length=100, label="Ad")
    last_name = forms.CharField(max_length=100, label="Soyad")

    email = forms.EmailField(label="E-poçt")

    password = forms.CharField(
        widget=forms.PasswordInput,
        label="Şifrə"
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput,
        label="Şifrəni təkrar daxil edin"
    )

    def clean_email(self):
        email = self.cleaned_data['email']

        if not email.endswith('@azmiu.edu.az'):
            raise forms.ValidationError(
                "Yalnız @azmiu.edu.az e-poçtundan istifadə edin."
            )

        return email

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password:
            if password != confirm_password:
                raise forms.ValidationError(
                    "Şifrələr bir-birinə uyğun deyil."
                )

        return cleaned_data

# 2. MODELFORM: Tələbə müraciəti
class ApplicationModelForm(forms.ModelForm):

    class Meta:
        model = Application
        fields = [
            'first_name',
            'last_name',
            'email',
            'age',
            'message',
        ]

        labels = {
            'first_name': 'Ad',
            'last_name': 'Soyad',
            'email': 'E-poçt',
            'age': 'Yaş',
            'message': 'Müraciət haqqında',
        }

    def clean_email(self):
        email = self.cleaned_data['email']

        if not email.endswith('@azmiu.edu.az'):
            raise forms.ValidationError(
                "E-poçt @azmiu.edu.az ilə bitməlidir."
            )

        return email

    def clean_age(self):
        age = self.cleaned_data['age']

        if age < 16 or age > 60:
            raise forms.ValidationError(
                "Yaş 16 ilə 60 arasında olmalıdır."
            )

        return age