from django.shortcuts import render, redirect
from .models import Student, Course, Enrollment
from .forms import StudentForm, CourseForm, EnrollmentForm

def home(request):
    return render(request, "enrollment/home.html")


def students(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("enrollment:students")
    else:
        form = StudentForm()

    all_students = Student.objects.all().order_by("student_id")
    return render(request, "enrollment/students.html", {"form": form, "students": all_students})


def courses(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("enrollment:courses")
    else:
        form = CourseForm()

    all_courses = Course.objects.all().order_by("code")
    return render(request, "enrollment/courses.html", {"form": form, "courses": all_courses})


def enrolment(request):
    if request.method == "POST":
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("enrollment:enrolment")
    else:
        form = EnrollmentForm()

    all_enrolments = Enrollment.objects.select_related("student", "course").all()
    context = {"form": form, "enrolments": all_enrolments}
    return render(request, "enrollment/enrolment.html", context)