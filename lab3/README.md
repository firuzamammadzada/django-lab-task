
# Laboratoriya №3 – Django-da sorğuların idarəedilməsi

## Məqsəd
Django-da verilənlər bazası bağlantısı,
SQL sorğuları və tranzaksiyalarla işləmək.

## Görülən işlər
1. SQLite verilənlər bazası konfiqurasiya edildi.
2. Student modeli yaradıldı.
3. makemigrations və migrate icra edildi.
4. django.db.connection istifadə edildi.
5. SQL vasitəsilə cədvəl yaradıldı.
6. INSERT ilə məlumat əlavə edildi.
7. SELECT ilə məlumat oxundu.
8. transaction.atomic() ilə tranzaksiya yaradıldı.
9. Xəta vasitəsilə rollback nümayiş etdirildi.
10. connection.close() ilə bağlantı bağlandı.
11. Bağlantının statusu yoxlanıldı.

## Layihəni işə salmaq

1. Virtual mühiti aktivləşdirin.
2. Lab3 qovluğuna daxil olun.
3. Paketləri quraşdırın:
   pip install -r ../requirements.txt
4. Miqrasiyaları icra edin:
   python manage.py migrate
5. Serveri başladın:
   python manage.py runserver

## Test ünvanı
http://127.0.0.1:8000/db-demo/
