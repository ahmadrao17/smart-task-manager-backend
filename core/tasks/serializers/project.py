from rest_framework import serializers
from tasks.models.user import User
from tasks.models.project import Project


class ProjectSerializer(serializers.ModelSerializer):
    manager = serializers.ReadOnlyField(source='manager.email')
    members = serializers.PrimaryKeyRelatedField(many=True, queryset=User.objects.all(), required=False)
    
    class Meta:
        model = Project
        fields = ['id', 'name', 'description', 'members', 'manager', 'created_at']