from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from datetime import datetime

class Package(models.Model):
    """Travel packages available for booking"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    duration = models.IntegerField(help_text="Duration in days", validators=[MinValueValidator(1)])
    destination = models.CharField(max_length=100)
    image = models.ImageField(upload_to='packages/', null=True, blank=True)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']


class UserProfile(models.Model):
    """Extended user profile with phone number"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField(max_length=15)
    is_admin = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - {'Admin' if self.is_admin else 'User'}"


class Booking(models.Model):
    """Travel package bookings"""
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    package = models.ForeignKey(Package, on_delete=models.CASCADE, related_name='bookings')
    booking_date = models.DateTimeField(auto_now_add=True)
    travel_date = models.DateField()
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='pending')
    number_of_travelers = models.IntegerField(validators=[MinValueValidator(1)], default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, editable=False)
    special_requests = models.TextField(blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.total_price = self.package.price * self.number_of_travelers
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username} - {self.package.name} ({self.status})"

    class Meta:
        ordering = ['-booking_date']
