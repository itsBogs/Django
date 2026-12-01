from django.db import migrations


def update_student_ids(apps, schema_editor):
    Student = apps.get_model('students', 'Student')
    for student in Student.objects.order_by('pk').iterator():
        student.student_id = f'23-SC-{student.pk:04d}'
        student.save(update_fields=['student_id'])


class Migration(migrations.Migration):
    dependencies = [('students', '0005_teacher_and_automatic_student_id')]
    operations = [migrations.RunPython(update_student_ids, migrations.RunPython.noop)]
