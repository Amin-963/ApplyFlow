from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class JobApplication(models.Model):
    STATUS_CHOICES = [("wishlist","Wishlist"),("applied","Applied"),("interview","Interview"),("offer","Offer"),("rejected","Rejected")]

    company = models.CharField(max_length=150)
    position = models.CharField(max_length=150)
    job_url = models.URLField(blank=True)
    location = models.CharField(max_length=150,blank=True)
    work_type = models.CharField(max_length=15,blank=True, choices=[("remote","Remote"),("hybrid","Hybrid"),("on-site","On-site")])
    salary = models.CharField(max_length=30,blank=True)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default="wishlist")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name="job_applications")
    notes = models.TextField(max_length=500,blank=True)
    