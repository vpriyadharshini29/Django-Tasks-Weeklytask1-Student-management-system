from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.generic import ListView, DetailView
from .models import Student, Course, Enrollment
from .forms import StudentForm, CourseForm

# ✅ Only staff can manage courses
def staff_required(user):
    return user.is_staff


class StudentListView(ListView):
    model = Student
    template_name = "students/student_list.html"
    context_object_name = "students"


class StudentDetailView(DetailView):
    model = Student
    template_name = "students/student_detail.html"
    context_object_name = "student"


@login_required
def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("student_list")
    else:
        form = StudentForm()
    return render(request, "students/student_form.html", {"form": form})


@user_passes_test(staff_required)
def add_course(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("student_list")
    else:
        form = CourseForm()
    return render(request, "students/course_form.html", {"form": form})


@login_required
def enroll_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    courses = Course.objects.all()

    if request.method == "POST":
        course_id = request.POST.get("course")
        course = get_object_or_404(Course, id=course_id)
        Enrollment.objects.create(student=student, course=course)
        return redirect("student_detail", pk=student.id)

    return render(request, "students/enroll_form.html", {"student": student, "courses": courses})
