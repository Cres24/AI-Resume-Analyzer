
from django.contrib import admin
from .models import Job


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'company',
        'user',
        'created_at'
    )

    search_fields = ('title', 'company', 'user__username')
    list_filter = ('created_at',)
