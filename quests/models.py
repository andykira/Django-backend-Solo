from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class Quest(models.Model):
    DIFFICULTY_CHOICES = (
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    )

    CATEGORY_CHOICES = (
        ('fitness', 'Fitness'),
        ('study', 'Study'),
        ('work', 'Work'),
        ('coding', 'Coding'),
        ('personal', 'Personal'),
        ('other', 'Other'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other')
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES)
    xp_reward = models.IntegerField()
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.title