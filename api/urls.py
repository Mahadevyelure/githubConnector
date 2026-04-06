from django.urls import path
from . import views


urlpatterns = [
    path('repos/', views.get_repos),
    path('issues/', views.list_issues),
    path('create-issue/', views.create_issue),
    path('commits/', views.get_commits),
    path('create-pr/', views.create_pr),  # bonus
]