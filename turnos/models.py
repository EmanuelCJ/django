from django.db import models

# Create your models here.
class Turno(models.Model):
    doctor = models.ForeignKey('doctors.Doctor', on_delete=models.CASCADE)
    patient_name = models.CharField(max_length=100)
    appointment_date = models.DateTimeField()
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Turno: {self.patient_name} con Dr. {self.doctor.first_name} {self.doctor.last_name} el {self.appointment_date}" 