from django.db import migrations, models


def reformat_existing_student_ids(apps, schema_editor):
    Student = apps.get_model('students', 'Student')
    for student in Student.objects.order_by('pk').iterator():
        student.student_id = f'22-SN-{student.pk:05d}'
        student.save(update_fields=['student_id'])


class Migration(migrations.Migration):
    dependencies = [('students', '0004_student_crud_fields')]
    operations = [
        migrations.AlterField('student', 'student_id', models.CharField(blank=True, max_length=20, unique=True)),
        migrations.RunPython(reformat_existing_student_ids, migrations.RunPython.noop),
        migrations.CreateModel(
            name='Teacher',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100)),
                ('department', models.CharField(max_length=100)),
                ('email', models.EmailField(max_length=254, unique=True)),
            ],
        ),
    ]
