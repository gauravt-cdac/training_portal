from django.urls import path
from . import views

urlpatterns = [

    path('',views.home,name='home'),
    path('academy/courses/',views.courses,name='course'),
    path('academy/trainers/',views.trainer_list,name='trainer'),
    path('academy/students/',views.student_list,name='student'),
]
