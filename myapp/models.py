from django.db import models


GENDER_CHOICES = [
    ('male', 'Male'),
    ('female', 'Female'),
    ('other', 'Other'),
]

class Person(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    address = models.TextField()
    agree = models.BooleanField(default=False)
    interests = models.JSONField(default=list)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    email = models.EmailField(unique=True)
    mobile_no = models.CharField(max_length=10)
    profile_image = models.ImageField(upload_to='person_profiles/', null=True, blank=True)

    def __str__(self):
        return self.name
