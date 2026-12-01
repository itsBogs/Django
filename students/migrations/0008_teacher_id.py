from django.db import migrations, models


def populate_teacher_ids(apps, schema_editor):
    Teacher = apps.get_model('students', 'Teacher')
    for teacher in Teacher.objects.all().iterator():
        teacher.teacher_id = f'23-TC-{teacher.pk:04d}'
        teacher.save(update_fields=['teacher_id'])


class Migration(migrations.Migration):
    dependencies = [('students', '0007_split_person_names')]
    operations = [
        migrations.AddField('teacher', 'teacher_id', models.CharField(blank=True, max_length=20, null=True, unique=True)),
        migrations.RunPython(populate_teacher_ids, migrations.RunPython.noop),
        migrations.AlterField('teacher', 'teacher_id', models.CharField(blank=True, max_length=20, unique=True)),
    ]
