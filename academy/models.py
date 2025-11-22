from django.db import models

# Create your models here.
class Course(models.Model):
    course_name = models.CharField(max_length=50)
    description = models.TextField(max_length=200)
    duration = models.IntegerField()
    course_image = models.ImageField(upload_to='media_img/', blank=True, null=True)

    def __str__(self):
        return self.course_name


class Trainer(models.Model):
    EXP_CHOICES = [
        ('Python', 'Python'),
        ('Django', 'Django'),
        ('Data Science', 'Data Science'),
    ]

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    expertise = models.CharField(max_length=50, choices=EXP_CHOICES)
    trainer_pic = models.ImageField(upload_to='trainer_pics/', blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField()
    is_active = models.BooleanField(default=False)
    enrolled_course = models.ForeignKey(Course,on_delete=models.SET_NULL,blank=True,null=True)
    trainer = models.ForeignKey(Trainer,on_delete=models.SET_NULL,blank = True,null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"