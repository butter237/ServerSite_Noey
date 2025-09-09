from django.urls import path
from . import views

urlpatterns = [
    path("",views.IndexView.as_view(), name="index"),
    path("professor/",views.ProfessorView.as_view(), name="professor"),
    path("course/",views.CourseView.as_view(), name="course"),
    path("faculty/",views.FacultyView.as_view(), name="faculty"),
    path("create_student/",views.Create_studentView.as_view(), name="create_student"),
]