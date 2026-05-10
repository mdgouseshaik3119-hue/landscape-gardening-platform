from django.db import migrations


def set_medium_priority(apps, schema_editor):

    Service = apps.get_model(
        'appointments',
        'Service'
    )

    Service.objects.all().update(
        priority='medium'
    )


class Migration(migrations.Migration):

    dependencies = [
        ('appointments', '0002_add_priority'),
    ]

    operations = [
        migrations.RunPython(
            set_medium_priority
        )
    ]