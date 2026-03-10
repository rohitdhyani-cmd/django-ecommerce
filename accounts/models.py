from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE) # User se connect kiya
    phone = models.CharField(max_length=15)
    dob = models.DateField()

    def __str__(self):
        return self.user.username