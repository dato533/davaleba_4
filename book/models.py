from django.db import models

class Book(models.Model):
    author = models.CharField(max_length=70)
    title = models.TextField()

    def __str__(self):
        return self.author
