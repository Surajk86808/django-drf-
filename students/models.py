from django.db import models

# Create your models here.
class Student(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=20)
    age = models.IntegerField()
    branch = models.CharField(max_length=10, null=True, blank=True)

    
    def __str__(self):
        return self.name
