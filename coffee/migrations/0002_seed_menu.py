from django.db import migrations


MENU_ITEMS = [
    ("Espresso", "18000.00"),
    ("Americano", "20000.00"),
    ("Cappuccino", "25000.00"),
    ("Cafe Latte", "25000.00"),
    ("Kopi Susu Gula Aren", "22000.00"),
    ("Caramel Macchiato", "28000.00"),
    ("Mocha", "27000.00"),
    ("Vanilla Latte", "27000.00"),
    ("Matcha Latte", "26000.00"),
    ("Chocolate", "23000.00"),
]


def seed_menu(apps, schema_editor):
    Coffee = apps.get_model("coffee", "Coffee")
    database = schema_editor.connection.alias
    for name, price in MENU_ITEMS:
        Coffee.objects.using(database).get_or_create(
            name=name,
            defaults={"price": price, "quantity": 30},
        )


class Migration(migrations.Migration):

    dependencies = [
        ("coffee", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_menu, migrations.RunPython.noop),
    ]
