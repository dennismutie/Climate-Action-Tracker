from django.db import models
from django.contrib.auth.models import User

class ClimateAction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=50, choices=[
        ('transport', 'Sustainable Transport'),
        ('energy', 'Energy Saving'),
        ('waste', 'Waste Reduction'),
        ('food', 'Sustainable Food'),
        ('other', 'Other')
    ])
    co2_saved = models.FloatField(default=0.0)
    action_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    points = models.IntegerField(default=0)  # Add this field

    def __str__(self):
        return self.title