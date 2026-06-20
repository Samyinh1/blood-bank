from django.db import models


BLOOD_GROUPS = [
    ('A+', 'A+'), ('A-', 'A-'),
    ('B+', 'B+'), ('B-', 'B-'),
    ('AB+', 'AB+'), ('AB-', 'AB-'),
    ('O+', 'O+'), ('O-', 'O-'),
]

STATUS_CHOICES = [
    ('available', 'Available'),
    ('low', 'Low'),
    ('critical', 'Critical'),
]


class BloodStock(models.Model):
    blood_group = models.CharField(max_length=5, choices=BLOOD_GROUPS, unique=True)
    units = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='available')
    last_updated = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if self.units == 0:
            self.status = 'critical'
        elif self.units < 5:
            self.status = 'low'
        else:
            self.status = 'available'
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.blood_group} — {self.units} units"


class Donor(models.Model):
    name = models.CharField(max_length=100)
    blood_group = models.CharField(max_length=5, choices=BLOOD_GROUPS)
    age = models.PositiveIntegerField()
    contact = models.CharField(max_length=15)
    units_donated = models.PositiveIntegerField(default=1)
    donated_on = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.blood_group})"


class Request(models.Model):
    STATUS = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]
    patient_name = models.CharField(max_length=100)
    blood_group = models.CharField(max_length=5, choices=BLOOD_GROUPS)
    units_required = models.PositiveIntegerField(default=1)
    hospital = models.CharField(max_length=150)
    contact = models.CharField(max_length=15)
    status = models.CharField(max_length=10, choices=STATUS, default='pending')
    requested_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient_name} — {self.blood_group} ({self.status})"
