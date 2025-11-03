from rest_framework import serializers
from tasks.models.user import User
from tasks.models.task import Task


class ProjectSerializer(serializers.ModelSerializer):
    
    
    class Meta:
        model = Task
        fields = ['id', 'name', 'description', 'members', 'manager', 'created_at']