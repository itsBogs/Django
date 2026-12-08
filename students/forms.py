from django import forms

from .models import Course, Student, Teacher


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['name']
        labels = {'name': 'Course name'}

    def clean_name(self):
        return self.cleaned_data['name'].strip()


class StudentForm(forms.ModelForm):
    YEAR_LEVEL_CHOICES = [
        (1, 'First year'),
        (2, 'Second year'),
        (3, 'Third year'),
        (4, 'Fourth year'),
    ]
    year_level = forms.TypedChoiceField(
        choices=YEAR_LEVEL_CHOICES,
        coerce=int,
        empty_value=None,
        label='Year level',
    )

    course = forms.ChoiceField(label='Course')

    class Meta:
        model = Student
        fields = ['first_name', 'middle_name', 'last_name','age', 'course', 'email', 'year_level']    #sex

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        registered = list(Course.objects.order_by('name').values_list('name', flat=True))
        existing = list(Student.objects.order_by('course').values_list('course', flat=True).distinct())
        names = sorted(set(registered + existing), key=str.casefold)
        self.fields['course'].choices = [('', 'Select a course')] + [(name, name) for name in names]

    def clean_year_level(self):
        year_level = self.cleaned_data.get('year_level')
        if year_level is not None and not 1 <= year_level <= 4:
            raise forms.ValidationError('Year level must be between 1 and 4.')
        return year_level

    def clean_first_name(self):
        first_name = self.cleaned_data['first_name'].strip()
        if len(first_name) < 2:
            raise forms.ValidationError('First name must be at least 2 characters long.')
        return first_name

    def clean_middle_name(self):
        middle_name = (self.cleaned_data.get('middle_name') or '').strip()
        if middle_name and len(middle_name) < 2:
            raise forms.ValidationError('Middle name must be at least 2 characters long.')
        return middle_name or None

    def clean_last_name(self):
        last_name = self.cleaned_data['last_name'].strip()
        if len(last_name) < 2:
            raise forms.ValidationError('Last name must be at least 2 characters long.')
        return last_name

    def clean_age(self):
        age = self.cleaned_data['age']
        if age < 1 or age > 120:
            raise forms.ValidationError('Enter an age between 1 and 120.')
        return age

    def clean_course(self):
        course = self.cleaned_data['course'].strip()
        if not course:
            raise forms.ValidationError('Enter the student course.')
        return course


class TeacherForm(forms.ModelForm):
    department = forms.ChoiceField(label='Department')

    class Meta:
        model = Teacher
        fields = ['first_name', 'middle_name', 'last_name', 'department', 'email', 'year_level_taught']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        course_names = list(Course.objects.order_by('name').values_list('name', flat=True))
        course_names += list(
            Student.objects.order_by('course').values_list('course', flat=True).distinct()
        )
        existing_departments = list(
            Teacher.objects.exclude(department='')
            .order_by('department')
            .values_list('department', flat=True)
            .distinct()
        )
        departments = sorted(set(course_names + existing_departments), key=str.casefold)
        self.fields['department'].choices = [('', 'Select a department or course')] + [
            (name, name) for name in departments
        ]

    def clean_first_name(self):
        first_name = self.cleaned_data['first_name'].strip()
        if len(first_name) < 2:
            raise forms.ValidationError('First name must be at least 2 characters long.')
        return first_name

    def clean_middle_name(self):
        middle_name = (self.cleaned_data.get('middle_name') or '').strip()
        if middle_name and len(middle_name) < 2:
            raise forms.ValidationError('Middle name must be at least 2 characters long.')
        return middle_name or None

    def clean_last_name(self):
        last_name = self.cleaned_data['last_name'].strip()
        if len(last_name) < 2:
            raise forms.ValidationError('Last name must be at least 2 characters long.')
        return last_name

    def clean_department(self):
        department = self.cleaned_data['department'].strip()
        if not department:
            raise forms.ValidationError('Enter the teacher department.')
        return department
