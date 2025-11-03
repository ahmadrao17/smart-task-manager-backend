from django.urls import path
from tasks.views.user import RegisterUserView, LoginUserView
from tasks.views.project import ProjectListCreateView, ProjectDetailView


urlpatterns = [
    path('register/', RegisterUserView.as_view(), name='register_user'),
    path('login/', LoginUserView.as_view(), name='login'),
    path('projects/', ProjectListCreateView.as_view(), name='project-list'),
    path('projects/<int:pk>/', ProjectDetailView.as_view(), name='register_user'),
]
