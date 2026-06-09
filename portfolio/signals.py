from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from allauth.socialaccount.models import SocialAccount
from .models import Profile

@receiver(post_save, sender=SocialAccount)
def create_user_profile(sender, instance, created, **kwargs):
        if created and instance.provider == "github":
                Profile.objects.get_or_create(
                        user = instance.user,
                        github_username = instance.uid
                )