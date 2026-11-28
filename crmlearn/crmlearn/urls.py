from crm.views import (
    AppointmentListCreateView,
    AppointmentRetrieveUpdateView,
    DoctorListCreateView,
    DoctorRetrieveUpdateView,
    PatientListCreateView,
    PatientRetrieveUpdateView,
)
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/doctors', DoctorListCreateView.as_view()),
    path('api/v1/doctors/<int:pk>', DoctorRetrieveUpdateView.as_view()),
    path('api/v1/patients', PatientListCreateView.as_view()),
    path('api/v1/patients/<int:pk>', PatientRetrieveUpdateView.as_view()),
    path('api/v1/appointments', AppointmentListCreateView.as_view()),
    path('api/v1/appointments/<int:pk>', AppointmentRetrieveUpdateView.as_view()),
]
