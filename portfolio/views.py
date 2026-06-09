from django.http.response import HttpResponse as HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import TemplateView, DetailView, View
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Profile, FeaturedRepository
from .services import GitHubService
from allauth.socialaccount.models import SocialAccount
from django.core.cache import cache

class HomeView(TemplateView):
        template_name = 'portfolio/home.html'

        def dispatch(self, request, *args, **kwargs):
                if(request.user.is_authenticated):
                        return redirect("dashboard")
                return super().dispatch(request, *args, **kwargs)

class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = "portfolio/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        profile, created = Profile.objects.get_or_create(user=self.request.user)     
        try:
            social_account = SocialAccount.objects.get(user=self.request.user, provider='github')
            real_github_username = social_account.extra_data.get('login')
            cache.delete(f"gh_analytics_{real_github_username}") # My suspicion is that aggressive caching is setting my old data
            cache.delete(f"gh_analytics_{profile.github_username}")
            if profile.github_username != real_github_username:
                profile.github_username = real_github_username
                profile.save()
        except SocialAccount.DoesNotExist:
            pass
        analytics = GitHubService.fetch_github_analytics(self.request.user, profile.github_username)
        context['profile'] = profile
        context['analytics'] = analytics
        context['featured_repo_ids'] = list(profile.featuredrepos.values_list('github_id', flat=True))
        return context
        
class ToggleFeaturedRepoView(LoginRequiredMixin, View):
    def post(self, request, *args, **kwargs):
        profile = request.user.portfolio_profile
        repo_id = request.POST.get('repo_id')
        repo_name = request.POST.get('repo_name')
        repo_lang = request.POST.get('repo_lang')
        repo_url = request.POST.get('repo_url')
        repo_desc = request.POST.get('repo_desc')

        existing = FeaturedRepository.objects.filter(profile=profile, github_id=repo_id)
        
        if existing.exists():
            existing.delete() # If its already pinned unpin it
        else:
            #upto 6 pins
            if profile.featuredrepos.count() < 6:
                FeaturedRepository.objects.create(
                    profile=profile,
                    github_id=repo_id,
                    repo_name=repo_name,
                    language=repo_lang,
                    html_url=repo_url,
                    description=repo_desc
                )
        return redirect('dashboard')

class PublicPortfolioView(DetailView):
    model = Profile

    template_name = "portfolio/public_portfolio.html"

    context_object_name = "profile"
    slug_field = "github_username"
    slug_url_kwarg = "username"

    def get_queryset(self):
        return Profile.objects.filter(is_public=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        profile = self.get_object()
        
        analytics = GitHubService.fetch_github_analytics(None, profile.github_username)
        
        context['analytics'] = analytics
        context['featuredrepos'] = profile.featuredrepos.all()
        return context