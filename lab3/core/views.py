
from django.http import HttpResponse
from django.db import connection, transaction


def database_demo(request):

    # 1. Cedvel yaratmaq
    with connection.cursor() as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS lab3_student (
                id INTEGER PRIMARY KEY,
                name VARCHAR(100),
                balance INTEGER
            )
        """)

    # 2. Melumat elave etmek
    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT OR IGNORE INTO lab3_student (id, name, balance) VALUES (%s, %s, %s)",
            [1, "Aysel", 500]
        )

    # 3. Melumat oxumaq
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT name, balance FROM lab3_student WHERE id = %s",
            [1]
        )
        student = cursor.fetchone()

    initial_balance = student[1]

    # 4. Transaction ve rollback
    try:
        with transaction.atomic():
            with connection.cursor() as cursor:
                cursor.execute(
                    "UPDATE lab3_student SET balance = balance - %s WHERE id = %s",
                    [100, 1]
                )

            raise ValueError("Sinaq xetasi")

    except ValueError:
        rollback_message = "Xeta bas verdi. Rollback edildi."

    # 5. Rollback-dan sonra melumati oxumaq
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT balance FROM lab3_student WHERE id = %s",
            [1]
        )
        final_balance = cursor.fetchone()[0]

    # 6. Verilenler bazasi baglantisini baglamaq
    connection.close()

    # 7. Baglanti statusunu yoxlamaq
    if connection.connection is None:
        status = "Baglanti baglidir."
    else:
        status = "Baglanti aciqdir."

    return HttpResponse(
        f"Telebe: {student[0]} <br>"
        f"Ilkin balans: {initial_balance} <br>"
        f"Rollback: {rollback_message} <br>"
        f"Son balans: {final_balance} <br>"
        f"Status: {status}"
    )
