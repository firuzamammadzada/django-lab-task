
# Laboratoriya №4 – Verilənlər bazası və modellər

## Məqsəd
Django ORM, SQLite və PostgreSQL ilə işləməyi öyrənmək.

## Yaradılmış modellər
1. Faculty – fakültə məlumatları.
2. Subject – fənn məlumatları.
3. Student – tələbə məlumatları.

## Modellər arasındakı əlaqələr
- ForeignKey: Student və Faculty arasında.
- ManyToManyField: Student və Subject arasında.

## Django Admin
Bütün modellər Admin paneldə qeydiyyatdan keçirilib.
Superuser yaradılaraq test məlumatları əlavə edilib.

## ORM əməliyyatları
- filter()
- exclude()
- order_by()
- annotate()
- select_related()

ORM sorğuları university/orm_queries.py faylında yerləşir.

## Verilənlər bazası
Layihədə SQLite istifadə olunur.
PostgreSQL üçün ayrıca konfiqurasiya nümunəsi settings.py faylında göstərilib.

## Quraşdırılma və işə salınma

1. Virtual mühiti aktivləşdirin.
2. Paketləri quraşdırın:

   python -m pip install -r ../requirements.txt

3. Miqrasiyaları icra edin:

   python manage.py migrate

4. Superuser yaradın:

   python manage.py createsuperuser

5. Serveri başladın:

   python manage.py runserver

6. ORM sorğularını yoxlayın:

   python manage.py shell

   exec(open("university/orm_queries.py").read())
