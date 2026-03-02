from django.db import models

# Create your models here.
class Employee(models.Model):
    emp_id  = models.IntegerField(primary_key=True)
    full_name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)

class Post(models.Model):
    post_id = models.IntegerField(primary_key=True)
    title = models.CharField(max_length=255)
    desc = models.TextField()

    def __str__(self):
        return self.title

class Comments(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    comment = models.TextField()

    def __str__(self):
        return self.comment