from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from .models import Progression

User = settings.AUTH_USER_MODEL

@receiver(post_save, sender=User)
def create_progression(sender, instance, created, **kwargs):
    if created:
        Progression.objects.create(user=instance)