from django.db import models

class ShortLink(models.Model):

    original_url = models.URLField()

    code = models.CharField(
        max_length=20,
        unique=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    expires_at = models.DateTimeField(
        null=True,
        blank=True
    )

    visit_count = models.IntegerField(
        default=0
    )

    def __str__(self):
        return self.code