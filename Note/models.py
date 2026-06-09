from django.db import models
from Account.models import Users

# Create your models here.
class Note(models.Model):
    user = models.ForeignKey(Users, on_delete=models.CASCADE, blank=True)
    title = models.CharField(max_length=155)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    
    def __str__(self):
        return self.title
    