# tracker/models.py
from django.db import models
from django.contrib.auth.models import User

class Anime(models.Model):
    STATUS_CHOICES = [
        ('to_watch', 'To Watch'),
        ('watching', 'Currently Watching'),
        ('completed', 'Completed'),
        ('dropped', 'Dropped'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    episodes = models.IntegerField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='to_watch')
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 11)], null=True, blank=True)
    date_added = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date_added']
    
    def __str__(self):
        return self.title