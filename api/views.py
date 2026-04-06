from django.shortcuts import render

import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .github_service import GitHubService
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

# Create your views here.



#Fetch Repos API
@swagger_auto_schema(
    method='get',
    operation_description="Fetch repositories for a GitHub user",
    manual_parameters=[
        openapi.Parameter('username', openapi.IN_QUERY, description="GitHub Username", type=openapi.TYPE_STRING)
    ]
)



@api_view(['GET'])
def get_repos(request):
    username = request.GET.get('username')
    data = GitHubService.get_repos(username)
    return Response(data)



#List Issues

@swagger_auto_schema(
    method='get',
    operation_description="List issues for a repository",
    manual_parameters=[
        openapi.Parameter('owner', openapi.IN_QUERY, type=openapi.TYPE_STRING),
        openapi.Parameter('repo', openapi.IN_QUERY, type=openapi.TYPE_STRING),
    ]
)


@api_view(['GET'])
def list_issues(request):
    owner = request.GET.get('owner')
    repo = request.GET.get('repo')
    data = GitHubService.list_issues(owner, repo)
    return Response(data)


#Create Issue
@swagger_auto_schema(
    method='post',
    operation_description="Create a GitHub issue",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=['owner', 'repo', 'title'],
        properties={
            'owner': openapi.Schema(type=openapi.TYPE_STRING),
            'repo': openapi.Schema(type=openapi.TYPE_STRING),
            'title': openapi.Schema(type=openapi.TYPE_STRING),
            'body': openapi.Schema(type=openapi.TYPE_STRING),
        },
    )
)

@api_view(['POST'])
def create_issue(request):
    data = request.data
    response = GitHubService.create_issue(
        data['owner'],
        data['repo'],
        data['title'],
        data.get('body', '')
    )
    return Response(response)


#Fetch Commits
@swagger_auto_schema(
    method='get',
    operation_description="Fetch commits of a repository",
    manual_parameters=[
        openapi.Parameter('owner', openapi.IN_QUERY, type=openapi.TYPE_STRING),
        openapi.Parameter('repo', openapi.IN_QUERY, type=openapi.TYPE_STRING),
    ]
)
@api_view(['GET'])
def get_commits(request):
    owner = request.GET.get('owner')
    repo = request.GET.get('repo')
    data = GitHubService.get_commits(owner, repo)
    return Response(data)


#Create Pull Request
@swagger_auto_schema(
    method='post',
    operation_description="Create a Pull Request",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=['owner', 'repo', 'title', 'head', 'base'],
        properties={
            'owner': openapi.Schema(type=openapi.TYPE_STRING),
            'repo': openapi.Schema(type=openapi.TYPE_STRING),
            'title': openapi.Schema(type=openapi.TYPE_STRING),
            'head': openapi.Schema(type=openapi.TYPE_STRING),
            'base': openapi.Schema(type=openapi.TYPE_STRING),
            'body': openapi.Schema(type=openapi.TYPE_STRING),
        },
    )
)

@api_view(['POST'])
def create_pr(request):
    data = request.data
    response = GitHubService.create_pull_request(
        data['owner'],
        data['repo'],
        data['title'],
        data['head'],
        data['base'],
        data.get('body', '')
    )
    return Response(response)