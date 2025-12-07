from django.db import models

# Create your models here.


from django.contrib.auth.models import AbstractUser
from django.db import models

# Extend User for roles
class CustomUser(AbstractUser):
    mobile = models.CharField(max_length=15, unique=True)
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('user', 'User'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='user')




class Project(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField()
    owner = models.ForeignKey(CustomUser, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

class Task(models.Model):
    PRIORITY_CHOICES = (('Low', 'Low'), ('Medium', 'Medium'), ('High', 'High'))
    STATUS_CHOICES = (('Pending', 'Pending'), ('In Progress', 'In Progress'), ('Done', 'Done'))

    title = models.CharField(max_length=100)
    description = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES)
    due_date = models.DateField()
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='Pending')
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    assigned_to = models.ForeignKey(CustomUser, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
    


#2

class Project(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField()
    owner = models.ForeignKey(CustomUser, on_delete=models.CASCADE)

    def __str__(self):
        return self.title


#3

class Task(models.Model):
    PRIORITY_CHOICES = (('Low', 'Low'), ('Medium', 'Medium'), ('High', 'High'))
    STATUS_CHOICES = (('Pending', 'Pending'), ('In Progress', 'In Progress'), ('Done', 'Done'))

    title = models.CharField(max_length=100)
    description = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES)
    due_date = models.DateField()
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='Pending')
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    assigned_to = models.ForeignKey(CustomUser, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
