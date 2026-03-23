from django.contrib import admin

from .models import *
@admin.register(Quest)
class QuestAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_completed', )
    list_filter = ('is_completed',)
    search_fields = ('title', )

