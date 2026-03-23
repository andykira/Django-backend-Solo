from django.contrib import admin

from progression.models import Progression


@admin.register(Progression)
class ProgressionAdmin(admin.ModelAdmin):
    list_display = ('level', 'xp', 'user')
    search_fields = ('level', )
