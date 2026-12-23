
from django.contrib import admin

from .models import UploadedFile, ValidationResult


class ValidationResultInline(admin.TabularInline):
    model = ValidationResult
    extra = 0
    readonly_fields = (
        'row_number',
        'name',
        'email',
        'phone',
        'status',
        'errors',
    )
    can_delete = False
    show_change_link = True


@admin.register(UploadedFile)
class UploadedFileAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'file_name',
        'uploaded_by',
        'uploaded_at',
        'total_records',
        'valid_records',
        'invalid_records',
        'quality_score',
    )

    list_filter = (
        'uploaded_at',
        'uploaded_by',
    )

    search_fields = (
        'file_name',
        'uploaded_by__username',
    )

    readonly_fields = (
        'uploaded_at',
        'total_records',
        'valid_records',
        'invalid_records',
        'quality_score',
    )

    ordering = ('-uploaded_at',)

    inlines = [ValidationResultInline]


@admin.register(ValidationResult)
class ValidationResultAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'uploaded_file',
        'row_number',
        'name',
        'email',
        'phone',
        'status',
        'errors',
    )

    list_filter = (
        'status',
        'uploaded_file',
    )

    search_fields = (
        'name',
        'email',
        'phone',
        'errors',
        'uploaded_file__file_name',
    )

    readonly_fields = (
        'uploaded_file',
        'row_number',
        'name',
        'email',
        'phone',
        'status',
        'errors',
    )

    ordering = ('uploaded_file', 'row_number')

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
