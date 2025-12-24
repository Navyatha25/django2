from django.db import models

# Create your models here.
class CourseRegistration(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(max_length=150)
    course=models.CharField(max_length=100)
    phone=models.IntegerField()
    registered_at_data_and_time=models.DateTimeField(auto_now_add=True)