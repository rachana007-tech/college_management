from django.db import models

class student(models.Model):
    name=models.CharField(max_length=40)
    usn=models.IntegerField(unique=True)
    cgpa=models.FloatField()
    department=models.CharField(max_length=5)
    gender=models.CharField(max_length=10)

class subject(models.Model):
    name=models.CharField(max_length=40)
    subject_id=models.IntegerField(max_length=10)

class enrollment(models.Model):
    enroll_id=models.IntegerField(primary_key=True) 
    usn=models.ForeignKey(student,on_delete=models.CASCADE)  
    subject_id=models.ForeignKey(subject,on_delete=models.CASCADE)  
        

