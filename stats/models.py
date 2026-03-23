from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class Stat(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    strength = models.IntegerField(default=0)
    intelligence = models.IntegerField(default=0)
    discipline = models.IntegerField(default=0)
    endurance = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.user.username} stats"