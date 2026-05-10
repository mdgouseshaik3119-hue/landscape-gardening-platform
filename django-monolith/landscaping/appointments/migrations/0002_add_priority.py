from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('appointments', '0001_initial'),
    ]

    operations = [

        migrations.AddField(

            model_name='service',

            name='priority',

            field=models.CharField(

                max_length=20,

                choices=[
                    ('low', 'Low'),
                    ('medium', 'Medium'),
                    ('high', 'High')
                ],

                default='medium'
            )
        )
    ]