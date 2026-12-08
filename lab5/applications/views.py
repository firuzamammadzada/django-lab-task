
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .forms import RegistrationForm, ApplicationModelForm

# İstifadəçi qeydiyyatı
def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            User.objects.create_user(
                username=form.cleaned_data['email'],
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )

            return redirect('success')

    else:
        form = RegistrationForm()

    return render(request, 'applications/register.html', {
        'form': form
    })

# Tələbə müraciət forması
def application(request):
    if request.method == 'POST':
        form = ApplicationModelForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('success')

    else:
        form = ApplicationModelForm()

    return render(request, 'applications/application.html', {
        'form': form
    })

# Uğurlu əməliyyat səhifəsi
def success(request):
    return render(request, 'applications/success.html')