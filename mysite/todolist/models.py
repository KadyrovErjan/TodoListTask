from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxValueValidator, MinValueValidator

class UserProfile(AbstractUser):
    age = models.SmallIntegerField(validators=[MaxValueValidator(150), MinValueValidator(1)], null=True, blank=True)
    phone_number = PhoneNumberField(default='+996')
    data_registered = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.username

COMPLETED_CHOICES = (
    ('True', 'True'),
    ('False', 'False'),
)

class Task(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    action = models.CharField(max_length=100)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    completed = models.CharField(max_length=15, choices=COMPLETED_CHOICES, default=False)
    created = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title



