from django.shortcuts import render, redirect, get_object_or_404
from .forms import StudentForm
from .models import Student
from django.contrib.auth.decorators import login_required

from django.contrib.auth.forms import UserCreationForm
@login_required
def student_list(request):
    students = Student.objects.filter(owner=request.user)
    return render(request, 'students/student_list.html', {'students': students})
# Create your views here.
@login_required
def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)
            student.owner = request.user
            student.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'students/student_form.html', {'form': form})
@login_required
def student_update(request, id):
    student = get_object_or_404(Student, id=id, owner=request.user)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/student_form.html', {'form': form})
@login_required
def student_delete(request, id):
    student = get_object_or_404(Student, id=id, owner=request.user)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})
def home(request):
    return render(request, 'students/home.html')


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'students/signup.html', {'form': form})