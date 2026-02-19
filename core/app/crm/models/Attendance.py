from django.db import models
from django.utils import timezone

class Attendance(models.Model):

    employee = models.ForeignKey(
        "crm.Employee",
        on_delete=models.CASCADE,
        related_name="attendances"
    )

    check_in = models.DateTimeField()
    check_out = models.DateTimeField(null=True, blank=True)

    work_date = models.DateField(default=timezone.now)

    def __str__(self):
        return f"{self.employee} - {self.work_date}"
