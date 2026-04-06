import os
from turtle import title
from urllib import response
import requests
from dotenv import load_dotenv

load_dotenv()

class GitHubService:
    BASE_URL = "https://api.github.com"
    TOKEN = os.getenv("GITHUB_TOKEN")

    @classmethod
    def get_headers(cls):
        return {
            "Authorization": f"token {cls.TOKEN}",
            "Accept": "application/vnd.github.v3+json",
        }
    
    @classmethod
    def get_repos(cls, username):
        url = f"{cls.BASE_URL}/users/{username}/repos"
        response = requests.get(url, headers=cls.get_headers())
        return response.json()
    
    @classmethod
    def list_issues(cls, owner, repo):
        url = f"{cls.BASE_URL}/repos/{owner}/{repo}/issues"
        response = requests.get(url, headers=cls.get_headers())
        return response.json()
    



    @classmethod
    def create_issue(cls, owner, repo, title, body):
        url = f"{cls.BASE_URL}/repos/{owner}/{repo}/issues"
        data = {
            "title": title,
            "body": body
        }
        response = requests.post(url, json=data, headers=cls.get_headers())
        return response.json()
    
    @classmethod
    def get_commits(cls, owner, repo):
        url = f"{cls.BASE_URL}/repos/{owner}/{repo}/commits"
        response = requests.get(url, headers=cls.get_headers())
        return response.json()
    

    @classmethod
    def create_pull_request(cls, owner, repo, title, head, base, body):
        url = f"{cls.BASE_URL}/repos/{owner}/{repo}/pulls"
        data = {
            "title": title,
            "head": head, 
            "base": base,
            "body": body
        }
        response = requests.post(url, json=data, headers=cls.get_headers())
        return response.json()