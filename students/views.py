from django.shortcuts import get_object_or_404, redirect, render
from django.core.paginator import Paginator
from django.db.models import Max, Q

from .forms import CourseForm, StudentForm, TeacherForm
from .models import Course, Student, Teacher


def student_list(request):
    students = Student.objects.all().order_by('student_id')
    query = request.GET.get('q', '').strip()
    if query:
        students = students.filter(Q(first_name__icontains=query) | Q(middle_name__icontains=query) | Q(last_name__icontains=query) | Q(course__icontains=query) | Q(email__icontains=query) | Q(student_id__icontains=query))
    paginator = Paginator(students, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    all_students = Student.objects.all()
    course_names = set(Course.objects.values_list('name', flat=True))
    course_names.update(all_students.values_list('course', flat=True).distinct())
    course_stats = [
        {'course': course, 'total': all_students.filter(course=course).count()}
        for course in sorted(course_names, key=str.casefold)
    ]
    return render(request, 'students/student_list.html', {
        'students': page_obj.object_list, 'page_obj': page_obj, 'query': query, 'total_students': all_students.count(),
        'course_count': len(course_stats), 'filtered_count': paginator.count, 'course_stats': course_stats,
        'teacher_count': Teacher.objects.count(),
    })


def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    next_pk = (Student.objects.aggregate(max_pk=Max('pk'))['max_pk'] or 0) + 1
    return render(request, 'students/student_form.html', {
        'form': form, 'page_title': 'Add student',
        'student_id_preview': f'23-SC-{next_pk:04d}',
    })


def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/student_form.html', {
        'form': form, 'page_title': 'Edit student',
        'student_id_preview': student.student_id,
    })


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})


def teacher_create(request):
    if request.method == 'POST':
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('teacher_list')
    else:
        form = TeacherForm()
    next_pk = (Teacher.objects.aggregate(max_pk=Max('pk'))['max_pk'] or 0) + 1
    return render(request, 'students/teacher_form.html', {
        'form': form, 'page_title': 'Add teacher',
        'teacher_id_preview': f'23-TC-{next_pk:04d}',
    })


def teacher_list(request):
    teachers = Teacher.objects.all().order_by('last_name', 'first_name')
    query = request.GET.get('q', '').strip()
    if query:
        teachers = teachers.filter(Q(first_name__icontains=query) | Q(middle_name__icontains=query) | Q(last_name__icontains=query) | Q(department__icontains=query) | Q(email__icontains=query))
    paginator = Paginator(teachers, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'students/teacher_list.html', {
        'teachers': page_obj.object_list, 'page_obj': page_obj,
        'query': query, 'filtered_count': paginator.count, 'total_teachers': Teacher.objects.count(),
    })


def teacher_update(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            form.save()
            return redirect('teacher_list')
    else:
        form = TeacherForm(instance=teacher)
    return render(request, 'students/teacher_form.html', {
        'form': form, 'page_title': 'Edit teacher',
        'teacher_id_preview': teacher.teacher_id,
    })


def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        teacher.delete()
        return redirect('teacher_list')
    return render(request, 'students/teacher_confirm_delete.html', {'teacher': teacher})


def course_list(request):
    # Student.course is currently a text field, so older records can contain
    # course names that do not yet have a Course row and therefore have no pk
    # for the Edit/Delete actions. Register those names before rendering.
    student_course_names = (
        Student.objects.exclude(course='')
        .values_list('course', flat=True)
        .distinct()
    )
    for name in student_course_names:
        Course.objects.get_or_create(name=name)

    courses = Course.objects.order_by('name')
    course_rows = [
        {
            'course': course,
            'student_count': Student.objects.filter(course=course.name).count(),
            'teacher_count': Teacher.objects.filter(department=course.name).count(),
        }
        for course in courses
    ]
    return render(request, 'students/course_list.html', {'course_rows': course_rows})


def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    students = Student.objects.filter(course=course.name).order_by('last_name', 'first_name')
    # Teacher.department is the existing field used to associate teachers with
    # a course. Keep this roster separate from the student roster.
    teachers = Teacher.objects.filter(department=course.name).order_by('last_name', 'first_name')
    return render(request, 'students/course_detail.html', {
        'course': course, 'students': students, 'teachers': teachers,
    })


def course_create(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('course_list')
    else:
        form = CourseForm()
    return render(request, 'students/course_form.html', {'form': form, 'page_title': 'Add course'})


def course_update(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            old_name = course.name
            updated_course = form.save()
            if old_name != updated_course.name:
                Student.objects.filter(course=old_name).update(course=updated_course.name)
            return redirect('course_list')
    else:
        form = CourseForm(instance=course)
    return render(request, 'students/course_form.html', {
        'form': form, 'page_title': 'Edit course', 'course': course,
    })


def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)
    student_count = Student.objects.filter(course=course.name).count()
    error = ''
    if request.method == 'POST':
        if student_count:
            error = 'This course cannot be deleted while students are assigned to it. Reassign those students first.'
        else:
            course.delete()
            return redirect('course_list')
    return render(request, 'students/course_confirm_delete.html', {
        'course': course, 'student_count': student_count, 'error': error,
    })

