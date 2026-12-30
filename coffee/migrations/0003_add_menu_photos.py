from django.db import migrations


PHOTO_IDS = {
    "Espresso": "photo-1506372023823-741c83b836fe",
    "Americano": "photo-1509042239860-f550ce710b93",
    "Cappuccino": "photo-1541167760496-1628856ab772",
    "Cafe Latte": "photo-1509042239860-f550ce710b93",
    "Kopi Susu Gula Aren": "photo-1760175445000-0e01e193d1cd",
    "Caramel Macchiato": "photo-1541167760496-1628856ab772",
    "Mocha": "photo-1506372023823-741c83b836fe",
    "Vanilla Latte": "photo-1760175445000-0e01e193d1cd",
    "Matcha Latte": "photo-1759269106058-a52e5ac35e01",
    "Chocolate": "photo-1509042239860-f550ce710b93",
}


def add_menu_photos(apps, schema_editor):
    Coffee = apps.get_model("coffee", "Coffee")
    database = schema_editor.connection.alias
    for name, photo_id in PHOTO_IDS.items():
        image_url = (
            f"https://images.unsplash.com/{photo_id}"
            "?auto=format&fit=crop&w=960&q=80&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
        )
        Coffee.objects.using(database).filter(name=name, image="").update(image=image_url)


class Migration(migrations.Migration):

    dependencies = [
        ("coffee", "0002_seed_menu"),
    ]

    operations = [
        migrations.RunPython(add_menu_photos, migrations.RunPython.noop),
    ]
