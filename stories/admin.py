from django.contrib import admin
from .models import Story

# Register your models here.




@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'author',
        'language',
        'is_published',
        'created_at',
    )

    list_filter = ('language', 'is_published', 'created_at')
    search_fields = ('title', 'content', 'author__username')
    list_editable = ('is_published',)
    
