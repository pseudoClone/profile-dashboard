import requests
from django.core.cache import cache
from allauth.socialaccount.models import SocialToken

class GitHubService:
        @staticmethod
        def get_user_token(user):
                try:
                        token_obj = SocialToken.objects.get(account__user=user, account__provider = 'github')
                        return token_obj
                except SocialToken.DoesNotExist:
                        return None

        @classmethod
        def fetch_github_analytics(cls, user, github_username):
                cache_key = f"gh_analytics_{github_username}"
                cached_data = cache.get(cache_key)
                if cached_data:
                        return cached_data

                token = cls.get_user_token(user=user) if user and user.is_authenticated else None
                headers = {
                        "User-Agent": "DevPulse-App-pseudoClone",
                        "Accept": "application/vnd.github.v3+json"
                }

                url = f"https://api.github.com/users/{github_username}/repos?per_page=50&sort=updated"

                try:
                        response = requests.get(url=url, headers=headers, timeout=10)
                        if response.status_code != 200:
                                return None
                        repos = response.json()
                
                except requests.RequestException:
                        return None
                

                language_dict = {}
                total_stars = 0
                repo_list = []

                for r in repos:
                        if r.get('fork'):
                                continue
                        
                        total_stars += r.get('stargazers_count', 0)
                        lang = r.get('language')

                        if lang:
                                language_dict[lang] = language_dict.get(lang, 0) + 1

                        repo_list.append({
                                'id': r['id'],
                                'name': r['name'],
                                'lang' : lang or 'Unknown',
                                'url' : r['html_url'],
                                'desc': r['description'] or 'No description',
                                'stars' : r['stargazers_count']
                        })

                analytics = {
                        'total_repos': len(repo_list),
                        'total_stars' : total_stars,
                        'languages' : language_dict,
                        'raw_repos_list' : repo_list
                }

                cache.set(cache_key, analytics, timeout=7200) # Keep cache for 2 hours at least
                return analytics