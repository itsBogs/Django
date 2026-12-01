from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('students', '0008_teacher_id')]
    operations = [
        migrations.AddField(
            'teacher', 'year_level_taught',
            models.IntegerField(
                choices=[(1, 'First year'), (2, 'Second year'), (3, 'Third year'), (4, 'Fourth year')],
                default=1, verbose_name='Year level taught',
            ),
        ),
    ]
