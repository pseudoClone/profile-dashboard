from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
        user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='portfolio_profile')
        github_username = models.CharField(max_length=255)
        bio_override = models.TextField(blank=True, help_text="Custom Bio if you don't want to use GitHub bio")
        is_public = models.BooleanField(default=True, help_text="Toggle whether your portfolio is visible")
        theme_color = models.CharField(max_length=7, default="#30ff21", help_text="Hex code for portfolio color")

        def __str__(self) -> str:
                return f"{self.user.username}'s Profile"
        

class FeaturedRepository(models.Model):
        profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="featuredrepos")
        repo_name = models.CharField(max_length=255)
        github_id = models.IntegerField()
        '''
        https://docs.github.com/en/rest/users/users?apiVersion=2026-03-10#:~:text=Response%20with%20public%20and%20private%20profile%20information
        '''
        description = models.TextField(blank=True, null=True)
        language = models.CharField(max_length=50, blank=True, null=True)
        html_url = models.URLField()
        display_order = models.PositiveIntegerField(default=0)

        class Meta:
                ordering = ['display_order']
                unique_together = ('profile', 'github_id')

        def __str__(self) -> str:
                return f"{self.repo_name} ({self.profile.user.username})"