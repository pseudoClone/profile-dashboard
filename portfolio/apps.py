from django.apps import AppConfig


class PortfolioConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'portfolio'

    def ready(self) -> None:
        import portfolio.signals
        # Register the signal from portfolio/signal when the application starts
