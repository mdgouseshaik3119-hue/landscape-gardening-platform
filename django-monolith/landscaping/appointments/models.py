from django.db import models
from django.contrib.auth.models import User


class Client(models.Model):

    name = models.CharField(max_length=200)

    email = models.EmailField()

    phone = models.CharField(max_length=20)

    address = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)


class Service(models.Model):

    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High')
    ]

    name = models.CharField(max_length=200)

    description = models.TextField()

    base_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    duration_hours = models.IntegerField()

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default='medium'
    )

    is_active = models.BooleanField(default=True)


class Appointment(models.Model):

    STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled')
    ]

    client = models.ForeignKey(
        Client,
        on_delete=models.CASCADE
    )

    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE
    )

    scheduled_date = models.DateTimeField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES
    )

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)


class TeamMember(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    specialties = models.ManyToManyField(Service)

    is_available = models.BooleanField(default=True)