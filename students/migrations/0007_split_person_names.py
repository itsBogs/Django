from django.db import migrations, models


def split_existing_names(apps, schema_editor):
    for model_name in ('Student', 'Teacher'):
        Model = apps.get_model('students', model_name)
        for person in Model.objects.all().iterator():
            parts = (person.first_name or '').split()
            if not parts:
                continue
            person.first_name = parts[0]
            person.last_name = parts[-1] if len(parts) > 1 else ''
            person.middle_name = ' '.join(parts[1:-1]) or None
            person.save(update_fields=['first_name', 'middle_name', 'last_name'])


class Migration(migrations.Migration):
    dependencies = [('students', '0006_student_id_format')]
    operations = [
        migrations.RenameField('student', 'name', 'first_name'),
        migrations.AddField('student', 'middle_name', models.CharField(blank=True, max_length=100, null=True)),
        migrations.AddField('student', 'last_name', models.CharField(default='', max_length=100)),
        migrations.RenameField('teacher', 'name', 'first_name'),
        migrations.AddField('teacher', 'middle_name', models.CharField(blank=True, max_length=100, null=True)),
        migrations.AddField('teacher', 'last_name', models.CharField(default='', max_length=100)),
        migrations.RunPython(split_existing_names, migrations.RunPython.noop),
        migrations.AlterField('student', 'last_name', models.CharField(max_length=100)),
        migrations.AlterField('teacher', 'last_name', models.CharField(max_length=100)),
    ]
