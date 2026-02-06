from django.contrib import admin
from .models import BlogModel

# Register your models here.
@admin.register(BlogModel)
class BlogModelAdmin(admin.ModelAdmin):
    list_display=('title','writer','date_of_post','last_updated')
    list_filter=('writer','date_of_post')
    search_fields=('title','writer')