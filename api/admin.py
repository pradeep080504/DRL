from django.contrib import admin
from .models import Employee, Post, Comments

# Register your models here.
admin.site.register(Employee)
admin.site.register(Post)
admin.site.register(Comments)
