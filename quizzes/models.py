from django.db import models
from accounts.models import User

class Quiz(models.Model):
    title = models.CharField(max_length=100)
    question = models.TextField()
    answer = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quizzes', null=False) 
    created_at = models.DateTimeField(auto_now_add=True)
