from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Faculty, Professor, Course, Section, Student, StudentProfile 
from django.views import View
from django.db.models import Count, Value
from django.db.models.functions import Concat





# Create your views here.

# def index(request):
#     total_student = Student.objects.count()
#     context = {"total_student": total_student}
#     return render(request, "index.html",context)

class IndexView(View):

    def get(self, request):
        filter_value = request.GET.get('filter')
        search_txt= request.GET.get('search')

        filters = {}
        if filter_value == "":
            filters["full_name__icontains"] = search_txt
        elif filter_value == "email":
            filters["studentprofile__email__icontains"] = search_txt
        elif filter_value == "faculty":
            filters["faculty__name__icontains"] = search_txt

        student_list = Student.objects.annotate(
            full_name = Concat("first_name",Value(""), "last_name")
        ).filter(**filters)

        return render(request, "index.html",context={
            "total" : student_list.count(),
            "student_list" : student_list,
            "filter": filter_value,
            "search" : search_txt
        })
    
class ProfessorView(View):

    def get(self, request):
        filter_value = request.GET.get('filter')
        search_txt= request.GET.get('search')

        filters = {}
        if filter_value == "":
            filters["full_name__icontains"] = search_txt
        elif filter_value == "faculty":
            filters["faculty__name__icontains"] = search_txt

        professor_list = Student.objects.annotate(
            full_name = Concat("first_name",Value(""), "last_name")
        ).filter(**filters)

        return render(request, "professor.html",context={
            "total" : professor_list.count(),
            "professor_list" : professor_list,
            "filter": filter_value,
            "search" : search_txt
        })
    
class CourseView(View):

    def get(self, request):
        course_list = Course.objects.all()
        search_txt= request.GET.get('search')

        if search_txt:
            course_list = course_list.filter(course_name__icontains = search_txt)

        return render(request, "course.html",context={
            "total" : course_list.count(),
            "course_list" : course_list,
            "search" : search_txt

        })

class FacultyView(View):

    def get(self, request):
        search_txt= request.GET.get('search')
        
        faculty_list = Faculty.objects.annotate(
            professor_total = Count("professor", distinct = True),
            student_total = Count("student", distinct = True),
        )

        if search_txt:
            faculty_list = faculty_list.filter(name__icontains = search_txt)


        return render(request, "faculty.html",context={
            "total" : faculty_list.count(),
            "faculty_list" : faculty_list,
            "search" : search_txt
        })

class Create_studentView(View):
    def get(self, request):
        faculties = Faculty.objects.all()
        sections = Section.objects.all()

        return render(request, 'create_student.html',context={
            "faculties" : faculties,
            "sections" : sections
        })


    def post(self, request):
        student_id = request.POST.get('student_id')
        faculty = request.POST.get('faculty')
        faculty_object = Faculty.objects.get(pk=faculty)

        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        address = request.POST.get('address')

        section_ids = request.POST.get('section_ids')

        new_student = Student.objects.create(
            student_id = student_id,
            first_name = first_name,
            last_name = last_name,
            faculty = faculty_object
        )

        studentprofile = StudentProfile.objects.create(
            student = new_student,
            email = email,
            phone_number = phone_number,
            address = address
        )
        # ไม่ต้องเเบบ address = 'address'   

        new_student.enrolled_sections.set(section_ids)


        return redirect("/")
    