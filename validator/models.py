
from django.db import models
from django.conf import settings


class UploadedFile(models.Model):

    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='uploaded_files'
    )

    file = models.FileField(upload_to='csv_files/')

    file_name = models.CharField(max_length=255)

    uploaded_at = models.DateTimeField(auto_now_add=True)

    total_records = models.IntegerField(default=0)

    valid_records = models.IntegerField(default=0)

    invalid_records = models.IntegerField(default=0)

    quality_score = models.FloatField(default=0)

    def __str__(self):
        return self.file_name


class ValidationResult(models.Model):

    uploaded_file = models.ForeignKey(
        UploadedFile,
        on_delete=models.CASCADE,
        related_name='results'
    )

    row_number = models.IntegerField()

    name = models.CharField(max_length=255, blank=True)

    email = models.CharField(max_length=255, blank=True)

    phone = models.CharField(max_length=30, blank=True)

    status = models.CharField(max_length=10)

    errors = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} - {self.status}"
