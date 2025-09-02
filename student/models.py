from django.db import models

# Create your models here.
class student(models.Model):
    name=models.CharField(max_length=15)
    age=models.PositiveIntegerField()
    email=models.EmailField()
    pic=models.ImageField(upload_to='student_pic/')
    aadhar=models.FileField(upload_to='aadhar/')
    
    def __str__(self):
        return self.name