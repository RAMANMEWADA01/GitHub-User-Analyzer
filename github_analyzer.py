import requests
from functools import wraps
from collections import Counter
import datetime

def log_action(func):
    """Decorator to log function calls with timestamps."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[{datetime.datetime.now()}] Calling: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"[{datetime.datetime.now()}] Finished: {func.__name__}\n")
        return result
    return wrapper

class GitHubAPI:
    BASE_URL = "https://api.github.com/users/"

    def __init__(self, username: str):
        self.username = username
        self.headers = {"User-Agent": "GitHub-User-Analyzer"}

    @log_action
    def fetch_user(self):
        """Fetch GitHub user profile information."""
        url = self.BASE_URL + self.username
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()

    @log_action
    def fetch_repos(self):
        """Fetch GitHub user's public repositories."""
        url = f"{self.BASE_URL}{self.username}/repos"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()


class GitHubAnalyzer:

    def __init__(self, user_data: dict, repos_data: list):
        self.user_data = user_data
        self.repos_data = repos_data

    @log_action
    def get_basic_info(self):
        """Return followers, name, location, and public repo count."""
        return {
            "name": self.user_data.get("name"),
            "location": self.user_data.get("location"),
            "followers": self.user_data.get("followers"),
            "public_repos": self.user_data.get("public_repos"),
        }

    @log_action
    def analyze_languages(self):
        """Count the languages used in user's repositories."""
        languages = [repo.get("language") for repo in self.repos_data]
        languages = [lang for lang in languages if lang]  # Remove None
        return dict(Counter(languages))


def main():
    print("=== GitHub User Analyzer ===\n")

    username = input("Enter GitHub username: ").strip()

    api = GitHubAPI(username)

    try:
        user_data = api.fetch_user()
        repos_data = api.fetch_repos()

        analyzer = GitHubAnalyzer(user_data, repos_data)

        print("\n==== USER BASIC INFO ====")
        print(analyzer.get_basic_info())

        print("\n==== LANGUAGE USAGE ====")
        print(analyzer.analyze_languages())

    except Exception as e:
        print(f"\nError: {str(e)}")


if __name__ == "__main__":
    main()
