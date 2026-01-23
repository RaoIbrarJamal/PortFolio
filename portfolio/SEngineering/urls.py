from django.urls import path
from .views import BackendProjectsAPIView, DBProjectsAPIView, backend_projects_view, db_projects_view

urlpatterns = [
    

    # TEMPLATE URLs
    path('backend/', backend_projects_view, name='backend-template'),
    path('db-designing/', db_projects_view, name='db-template'),

    path('backend/projects/', BackendProjectsAPIView.as_view(), name='backend-projects'),
    path('db/projects/', DBProjectsAPIView.as_view(), name='db-projects'),
]
