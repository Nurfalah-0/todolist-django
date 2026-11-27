from django.contrib import admin

from .models import Todo


@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    """Admin interface untuk Todo model."""

    list_display = ('title', 'status_display', 'created_at', 'updated_at')
    list_filter = ('is_completed', 'created_at')
    search_fields = ('title', 'description')
    readonly_fields = ('created_at', 'updated_at')
    list_per_page = 25
    date_hierarchy = 'created_at'
    fieldsets = (
        ('Informasi Tugas', {
            'fields': ('title', 'description', 'is_completed')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    @admin.display(description='Status', ordering='is_completed')
    def status_display(self, obj):
        """Tampilkan status dengan badge."""
        if obj.is_completed:
            return '✓ Selesai'
        return '○ Belum Selesai'
