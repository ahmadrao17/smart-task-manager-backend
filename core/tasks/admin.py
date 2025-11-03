from django.contrib import admin
from .models.user import User
from .models.project import Project

admin.site.register(User)
admin.site.register(Project)