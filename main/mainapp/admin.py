from django.contrib import admin
from .models import Item, Match, Profile
# Register your models here.
admin.site.register([Item,Match,Profile])