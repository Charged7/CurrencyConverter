from django.db import models


class ExchangeRate(models.Model):
    currency = models.CharField(max_length=3)
    rate = models.DecimalField(max_digits=12, decimal_places=6)
    date = models.DateField()

    class Meta:
        unique_together = ('currency', 'date')
        ordering = ['-date']
        indexes = [
            models.Index(fields=['currency', 'date']),
        ]

    def __str__(self):
        return f'{self.currency} | {self.date} | {self.rate}'