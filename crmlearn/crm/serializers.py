from datetime import time, timedelta

from django.utils import timezone
from rest_framework import serializers

from .models import Appointment, Doctor, Patient


class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = '__all__'


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = '__all__'


class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = '__all__'

    def validate(self, data):

        # TODO: Вынести все эти константы в отдельный файл.
        APPOINTMENT_DURATION_MINUTES = 30
        APPOINTMENT_WINDOW_START = time(9, 0)
        APPOINTMENT_WINDOW_END = time(17, 30)
        APPOINTMENT_WINDOW_BREAK_START = time(12, 30)
        APPOINTMENT_WINDOW_BREAK_ENDS = time(14, 0)

        doctor = data.get('doctor') or self.instance.doctor
        datetime_from_request = data.get('datetime')
        time_from_request = datetime_from_request.time()

        if datetime_from_request <= timezone.now():
            raise serializers.ValidationError(
                {'Wrong time': 'You cant make an appointment in the past'}
            )

        if doctor.employment_status != Doctor.EmploymentStatus.ACTIVE:
            raise serializers.ValidationError(
                {
                    'Unnavalable doctor': 'You cant make an appointment to this doctor '
                    'as it is currently unnavailable'
                }
            )

        if not (
            (APPOINTMENT_WINDOW_START <= time_from_request < APPOINTMENT_WINDOW_END)
            and not (
                APPOINTMENT_WINDOW_BREAK_START <= time_from_request <= APPOINTMENT_WINDOW_BREAK_ENDS
            )
        ):
            raise serializers.ValidationError(
                {
                    'Wrong time': 'You cant make an appointment to this doctor as it is currently '
                    'outside his working hours'
                }
            )

        if doctor.appointments.filter(
            datetime__lt=datetime_from_request + timedelta(minutes=APPOINTMENT_DURATION_MINUTES),
            datetime__gt=datetime_from_request - timedelta(minutes=APPOINTMENT_DURATION_MINUTES),
        ).exclude(id=self.instance.id if self.instance else None):
            raise serializers.ValidationError(
                {
                    'Other appointments',
                    'You cant make an appointment to this doctor at this time '
                    'due to other appointments',
                }
            )
        return data
