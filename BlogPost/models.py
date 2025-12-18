from django.db import models

# Create your models here.
 

class BlogPost(models.Model):
    CATEGORY_CHOICES = [
        ('tech', 'Technology'),
        ('travel', 'Travel'),
        ('food', 'Food'),
        ('lifestyle', 'Lifestyle'),
    ]

    title = models.CharField(max_length=200)
    # This matches the category classes in your CSS (tech, travel, etc.)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES) 
    image = models.ImageField(upload_to='blog_images/')
    excerpt = models.TextField(max_length=200, help_text="Short description for the card")
    content = models.TextField(help_text="Full blog content")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title