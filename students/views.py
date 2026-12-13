
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test

from rest_framework import viewsets
from .serializers import StudentSerializer
from .permissions import IsAdminOrReadOnly

from .models import Student
from .forms import StudentForm


# ADMIN PERMISSION
def admin_required(view_func):
    return user_passes_test(
        lambda user: user.is_superuser,
        login_url='/accounts/login/'
    )(view_func)


# CREATE STUDENT - ADMIN ONLY
@login_required
@admin_required
def register_student(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()

    return render(request, 'students/register.html', {'form': form})


# READ STUDENTS - ALL LOGGED-IN USERS
@login_required
def student_list(request):

    students = Student.objects.all().order_by('-created_at')

    return render(
        request,
        'students/student_list.html',
        {'students': students}
    )


# UPDATE STUDENT - ADMIN ONLY
@login_required
@admin_required
def edit_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)

    return render(
        request,
        'students/edit_student.html',
        {'form': form}
    )


# DELETE STUDENT - ADMIN ONLY
@login_required
@admin_required
def delete_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(
        request,
        'students/delete_student.html',
        {'student': student}
    )


# REST API
class StudentViewSet(viewsets.ModelViewSet):

    queryset = Student.objects.all().order_by('-created_at')
    serializer_class = StudentSerializer
    permission_classes = [IsAdminOrReadOnly]
