from django.db import models
from django.conf import settings


class WasteScan(models.Model):
    CATEGORY_CHOICES = [
        ('biodegradable', 'Biodegradable'),
        ('non-biodegradable', 'Non-biodegradable'),
        ('recyclable', 'Recyclable'),
        ('hazardous', 'Hazardous'),
        ('e-waste', 'E-waste'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='scans/')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    confidence_score = models.FloatField()
    description = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.category} @ {self.created_at:%Y-%m-%d %H:%M}"
