from django.db import models
from django.contrib.auth.models import User

class ProjectIdea(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    requirements = models.TextField()
    idea = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Idea by {self.user.username} at {self.created_at}'
    
 # This model stores project ideas submitted by users, including their requirements and the idea itself.   
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.email})"
