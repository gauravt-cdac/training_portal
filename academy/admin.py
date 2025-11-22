from django.contrib import admin
from .models import Course, Trainer, Student

class CourseAdmin(admin.ModelAdmin):
    list_display = ('course_name', 'duration')
    search_fields = ('course_name',)
    list_filter = ('duration',)
    ordering = ('course_name',)

class TrainerAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'expertise')
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ('expertise',)
    ordering = ('first_name',)

class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name','last_name','email','is_active','enrolled_course','trainer')
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ('is_active', 'enrolled_course', 'trainer')
    ordering = ('first_name',)

admin.site.register(Course,CourseAdmin)
admin.site.register(Trainer,TrainerAdmin)
admin.site.register(Student,StudentAdmin)