from django.db import migrations, models


def populate_student_ids(apps, schema_editor):
    Student = apps.get_model('students', 'Student')
    for student in Student.objects.order_by('pk').iterator():
        student.student_id = f'22-SN-{student.pk:06d}'
        student.save(update_fields=['student_id'])


class Migration(migrations.Migration):
    dependencies = [('students', '0003_alter_student_jbjr_email')]
    operations = [
        migrations.RenameField('student', 'jbjr_name', 'name'),
        migrations.RenameField('student', 'jbjr_age', 'age'),
        migrations.RenameField('student', 'jbjr_course', 'course'),
        migrations.RenameField('student', 'jbjr_email', 'email'),
        migrations.AddField('student', 'year_level', models.IntegerField(default=1)),
        migrations.AddField('student', 'student_id', models.CharField(default='22-SN-000000', max_length=20)),
        migrations.RunPython(populate_student_ids, migrations.RunPython.noop),
        migrations.AlterField('student', 'email', models.EmailField(max_length=254, unique=True)),
        migrations.AlterField('student', 'student_id', models.CharField(default='22-SN-000000', max_length=20, unique=True)),
    ]
