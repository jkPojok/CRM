from django.core.validators import RegexValidator
from django.db import models


class Doctor(models.Model):
    class EmploymentStatus(models.TextChoices):
        ACTIVE = 'AC', 'Active'
        FIRED = 'FR', 'Fired'
        ON_VACATION = 'OV', 'On vacation'
        SICK_LEAVE = 'SL', 'Sick leave'
        INTERN = 'IN', 'intern'

    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    speciality = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    employment_status = models.CharField(
        max_length=11, choices=EmploymentStatus.choices, default=EmploymentStatus.ACTIVE
    )


class Patient(models.Model):
    phone_validator = RegexValidator(
        regex=r'^\+7\d{10}$',
        message='Phone number must follow the format: +71234567890',
    )

    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20, unique=True, validators=[phone_validator])
    date_of_birth = models.DateField()


class Appointment(models.Model):
    class AppointmentStatus(models.TextChoices):
        ACTIVE = 'AC', 'Active'
        COMPLETED = 'CP', 'Completed'
        CANCELED = 'CN', 'Canceled'
        MOVED = 'MV', 'Moved'

    datetime = models.DateTimeField()
    status = models.CharField(
        max_length=11,
        choices=AppointmentStatus.choices,
        default=AppointmentStatus.ACTIVE,
    )
    doctor = models.ForeignKey(Doctor, on_delete=models.PROTECT, related_name='appointments')
    patient = models.ForeignKey(Patient, on_delete=models.PROTECT, related_name='appointments')
