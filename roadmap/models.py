from django.db import models

# Create your models here.


class RoadmapItem(models.Model):
    title = models.CharField(max_length=200)         # e.g. "January 2045"
    description = models.TextField()                 # e.g. "Diam dolor ipsum..."
    date = models.DateField(blank=True, null=True)   # optional actual date for ordering
    position = models.PositiveIntegerField(default=0) # optional manual order
    image = models.ImageField(upload_to='roadmap/', blank=True, null=True)

    class Meta:
        ordering = ['position', 'date', 'id']       # sort by position, then date

    def __str__(self):
        return self.title
