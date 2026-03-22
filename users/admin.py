from django.contrib import admin
from .models import UserProfile
from .models import Subject

admin.site.register(UserProfile)
admin.site.register(Subject)