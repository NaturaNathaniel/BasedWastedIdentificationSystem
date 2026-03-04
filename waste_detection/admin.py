from django.contrib import admin
from .models import WasteScan


@admin.register(WasteScan)
class WasteScanAdmin(admin.ModelAdmin):
    list_display = ('user', 'category', 'confidence_score', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('user__username', 'description')
