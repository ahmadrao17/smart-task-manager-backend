from django.db import models
from .user import User
from .task import Task
from .project import Project

class ActivityLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activity_logs')
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='activity_logs', null=True, blank=True)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='activity_logs', null=True, blank=True)
    action = models.CharField(max_length=255)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    
    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.action} by {self.user.username} at {self.timestamp}"