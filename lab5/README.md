
# Laboratoriya №5 – Formalar (Forms)

## Məqsəd
Django Forms və ModelForms vasitəsilə qeydiyyat və tələbə müraciət portalı yaratmaq.

## İstifadə olunan texnologiyalar
- Python
- Django
- SQLite
- HTML

## Formlar
1. RegistrationForm – forms.Form əsasında yaradılıb.
2. ApplicationModelForm – forms.ModelForm əsasında yaradılıb.

## Validasiya
- clean_email() metodu ilə @azmiu.edu.az domeni yoxlanılır.
- clean() metodu ilə şifrələrin uyğunluğu yoxlanılır.
- clean_age() metodu ilə yaş məhdudiyyəti yoxlanılır.

## HTML şablonları
- register.html
- application.html
- success.html

Formlarda {% csrf_token %} istifadə olunub.
Validasiya xətaları istifadəçiyə göstərilir.

## Verilənlər bazası
Application modeli vasitəsilə tələbə müraciətləri SQLite bazasına yazılır.
Qeydiyyatdan keçən istifadəçilər Django User modelində saxlanılır.

## URL ünvanları
- /register/
- /application/
- /success/
- /admin/

## Layihənin işə salınması

1. Virtual mühiti aktivləşdirin.
2. Paketləri quraşdırın:

   python -m pip install -r ../requirements.txt

3. Miqrasiyaları icra edin:

   python manage.py migrate

4. Superuser yaradın:

   python manage.py createsuperuser

5. Serveri başladın:

   python manage.py runserver