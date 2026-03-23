from django.contrib import admin

from stats.models import Stat

@admin.register(Stat)
class StatAdmin(admin.ModelAdmin):
    list_display = ('user', 'strength', 'intelligence', 'discipline')
    list_filter = ('strength',)
