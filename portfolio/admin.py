from django.contrib import admin
from .models import Profile, FeaturedRepository

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
        list_display = ('user', 'github_username', 'is_public', 'theme_color')
        search_fields = ('github_username', 'user__username')

@admin.register(FeaturedRepository)
class FeaturedRepositoryAdmin(admin.ModelAdmin):
        list_display = ('repo_name', 'profile', 'language', 'display_order')
        list_filter = ('language',)
        search_fields = ('repo_name', 'profile__github_username')