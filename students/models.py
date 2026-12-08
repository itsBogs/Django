from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Student(models.Model):
  #  SEX_CHOICES = [
   #     ('M', 'Male'),
   #     ('F', 'Female'),
   # ]

   # sex = models.CharField(max_length=1, choices=SEX_CHOICES,blank=True, null=True)
    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True, null=True)
    last_name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    year_level = models.IntegerField(default=1)
    student_id = models.CharField(max_length=20, unique=True, blank=True)

    @property
    def name(self):
        return ' '.join(part for part in (self.first_name, self.middle_name, self.last_name) if part)

    def save(self, *args, **kwargs):
        if not self.student_id:
            # Save first so the database sequence can provide a unique serial.
            super().save(*args, **kwargs)
            self.student_id = f'23-SC-{self.pk:04d}'
            super().save(update_fields=['student_id'])
            return
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student_id} - {self.name}"


class Teacher(models.Model):
    YEAR_LEVEL_CHOICES = [
        (1, 'First year'),
        (2, 'Second year'),
        (3, 'Third year'),
        (4, 'Fourth year'),
    ]

    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True, null=True)
    last_name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    teacher_id = models.CharField(max_length=20, unique=True, blank=True)
    year_level_taught = models.IntegerField(
        choices=YEAR_LEVEL_CHOICES,
        default=1,
        verbose_name='Year level taught',
    )

    @property
    def name(self):
        return ' '.join(part for part in (self.first_name, self.middle_name, self.last_name) if part)

    def save(self, *args, **kwargs):
        if not self.teacher_id:
            super().save(*args, **kwargs)
            self.teacher_id = f'23-TC-{self.pk:04d}'
            super().save(update_fields=['teacher_id'])
            return
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name




