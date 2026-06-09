from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from allauth.socialaccount.models import SocialAccount
from .models import Profile

@receiver(post_save, sender=SocialAccount)
def create_user_profile(sender, instance, created, **kwargs):
        if created and instance.provider == "github":
                github_handle = instance.extra_data.get('login', instance.user.username)
                Profile.objects.get_or_create(
                        user = instance.user,
                        defaults={'github_username': github_handle}
                )