from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import render
from .models import Project
from .serializers import ProjectSerializer

class BackendProjectsAPIView(APIView):
    def get(self, request):
        projects = Project.objects.filter(subfield__name='backend')
        serializer = ProjectSerializer(projects, many=True)
        return Response(serializer.data)

class DBProjectsAPIView(APIView):
    def get(self, request):
        projects = Project.objects.filter(subfield__name='db_designing')
        serializer = ProjectSerializer(projects, many=True)
        return Response(serializer.data)

def backend_projects_view(request):
    projects = Project.objects.filter(subfield__name='backend')
    return render(
        request,
        'backend_projects.html',
        {'projects': projects}
    )


def db_projects_view(request):
    projects = Project.objects.filter(subfield__name='db_designing')
    return render(
        request,
        'db_projects.html',
        {'projects': projects}
    )