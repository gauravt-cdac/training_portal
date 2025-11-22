from django.shortcuts import render
from .models import Course, Student, Trainer

def home(request):
    total_courses = Course.objects.all().count()
    total_trainers = Trainer.objects.all().count()
    total_students = Student.objects.all().count()

    context = {
        'total_courses': total_courses,
        'total_trainers': total_trainers,
        'total_students': total_students,
    }

    return render(request, 'home.html', context)

def courses(request):
    courses = Course.objects.all()
    return render(request, 'course_list.html', {"courses": courses})

def trainer_list(request):
    trainers = Trainer.objects.all()
    context = {
        'trainers' : trainers,
    }
    return render(request,'trainer_list.html',context)

def student_list(request):
    students =  Student.objects.all()
    context = {
        'students':students
    }
    return render(request,'student_list.html',context)