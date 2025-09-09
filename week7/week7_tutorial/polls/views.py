from django.shortcuts import render, redirect

# Create your views here.
from django.http import HttpResponse
from .models import Question, Choice

# 1
# def index(request):
#     latest_question_list = Question.objects.order_by("-pub_date")[:5]
#     context = {"latest_question_list": latest_question_list}
#     return render(request, "index.html", context)

# # def index(request):
# #     return HttpResponse("This is the index page of polls app")

# def detail(request, question_id):
#     return HttpResponse("You're looking at question %s." % question_id)


# def vote(request, question_id):
#     return HttpResponse("You're voting on question %s." % question_id)

# 2
def index(request):
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    # 1. ดึงข้อมูล Question ล่าสุด 5 รายการจากฐานข้อมูล

    context = {"latest_question_list": latest_question_list}
    # 2. เก็บข้อมูลลงใน dictionary เพื่อส่งไปให้ template

    return render(request, "index.html", context)
    # 3. ส่งไฟล์ HTML พร้อมข้อมูล context ไปแสดงผล

    
def detail(request, question_id):
    question = Question.objects.get(pk=question_id)
    return render(request, "detail.html", {
        "question": question,
        "choices": question.choice_set.all().order_by("choice_text")
    })

def vote(request, question_id):
    question = Question.objects.get(pk=question_id)

    if request.method == "GET":
        return render(request, "vote.html", {
            "question": question,
            "choices": question.choice_set.all().order_by("choice_text")
        })
    elif request.method == "POST":
        choice_id = request.POST.get('choice')
        choice = Choice.objects.get(pk=choice_id)
        choice.votes += 1
        choice.save()
        return redirect("detail", question_id=question_id)