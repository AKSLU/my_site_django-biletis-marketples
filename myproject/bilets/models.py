from django.db import models

class Ticket(models.Model):
    TRANSPORT_CHOICES = [
        ('plane', 'Самолёт'),
        ('train', 'Поезд'),
    ]

    transport_type = models.CharField(max_length=10, choices=TRANSPORT_CHOICES)
    departure_city = models.CharField(max_length=100)
    arrival_city = models.CharField(max_length=100)
    departure_date = models.DateField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.get_transport_type_display()} | {self.departure_city} → {self.arrival_city} ({self.departure_date})"
