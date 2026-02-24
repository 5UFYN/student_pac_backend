from django.urls import path
from . import views

app_name = "enrollment"

urlpatterns = [
    path("", views.home, name="home"),
    path("students/", views.students, name="students"),
    path("courses/", views.courses, name="courses"),
    path("enrolment/", views.enrolment, name="enrolment"),
]