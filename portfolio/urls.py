# This is for app lelve routing btw. Think nextjs dynamic routes

from django.urls import path
from .views import HomeView, DashboardView, ToggleFeaturedRepoView, PublicPortfolioView

urlpatterns = [
        path('', HomeView.as_view(), name="home"), # django convention for view names
        path('dashboard/', DashboardView.as_view(), name='dashboard'),
        path('dashboard/toggle/', ToggleFeaturedRepoView.as_view(), name='toggle_featured'),
        path('@<str:username>/', PublicPortfolioView.as_view(), name='public_portfolio'),
        # Catch props
]