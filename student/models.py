from django.db import models

class Student(models.Model):
    GENDER_CHOICES = [('M', 'ប្រុស (Male)'), ('F', 'ស្រី (Female)')]

    student_id = models.CharField(max_length=20, unique=True)
    khmer_name = models.CharField(max_length=100)
    english_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    date_of_birth = models.DateField()
    major = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    gpa = models.DecimalField(max_digits=3, decimal_places=2)
    phone_number = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        ordering = ['student_id']

    def __str__(self):
        return f'{self.student_id} - {self.english_name}'