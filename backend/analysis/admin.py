
from django.contrib import admin
from .models import Analysis, SkillMatch, Recommendation


class SkillMatchInline(admin.TabularInline):
    model = SkillMatch
    extra = 0


class RecommendationInline(admin.TabularInline):
    model = Recommendation
    extra = 0


@admin.register(Analysis)
class AnalysisAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'resume',
        'job',
        'status',
        'overall_score',
        'created_at'
    )

    list_filter = ('status', 'created_at')
    search_fields = ('user__username', 'job__title')

    inlines = [SkillMatchInline, RecommendationInline]


admin.site.register(SkillMatch)
admin.site.register(Recommendation)
