from django.db import models


class Todo(models.Model):
    """Model untuk menampung data to-do list"""
    title = models.CharField(
        max_length=255,
        help_text="Judul tugas"
    )
    description = models.TextField(
        blank=True,
        null=True,
        help_text="Catatan singkat opsional"
    )
    is_completed = models.BooleanField(
        default=False,
        help_text="Status tugas: True = selesai, False = belum"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Todo"
        verbose_name_plural = "Todos"

    def __str__(self):
        status = "✓" if self.is_completed else "○"
        return f"{status} {self.title}"
