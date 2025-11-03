from rest_framework import generics, permissions
from tasks.models.project import Project
from tasks.serializers.project import ProjectSerializer
from tasks.permissions import IsManagerOrAdmin

class ProjectListCreateView(generics.ListCreateAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated, IsManagerOrAdmin]

    def perform_create(self, serializer):
        serializer.save(manager=self.request.user)

class ProjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated, IsManagerOrAdmin]
    
    def get_queryset(self):
        user = self.request.user
        if user.role in ['manager', 'admin']:
            return Project.objects.all()
        return Project.objects.filter(members=user) | Project.objects.filter(manager=user)