
from django.contrib import admin
from .models import Resume, ResumeProfile


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'user',
        'file_type',
        'uploaded_at'
    )

    search_fields = (
        'title',
        'user__username',
    )

    list_filter = ('file_type', 'uploaded_at')


@admin.register(ResumeProfile)
class ResumeProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'resume', 'full_name', 'email')
    search_fields = ('full_name', 'email')
