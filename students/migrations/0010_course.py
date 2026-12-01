from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('students', '0009_teacher_year_level_taught')]
    operations = [
        migrations.CreateModel(
            name='Course',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, unique=True)),
            ],
        ),
    ]
