from django.db import models

# Create your models here.

class contactservice (models.Model):
   yourname=models.CharField( max_length=250)
   youremail=models.CharField( max_length=150)
   subject=models.CharField( max_length=150)
   message=models.CharField( max_length=150)