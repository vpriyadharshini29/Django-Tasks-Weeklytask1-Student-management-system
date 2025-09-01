from django.urls import path
from .views import StudentListView, StudentDetailView, add_student, add_course, enroll_student

urlpatterns = [
    path("", StudentListView.as_view(), name="student_list"),
    path("student/<int:pk>/", StudentDetailView.as_view(), name="student_detail"),
    path("add-student/", add_student, name="add_student"),
    path("add-course/", add_course, name="add_course"),
    path("enroll/<int:student_id>/", enroll_student, name="enroll_student"),
]
