from django.db import models

class Role(models.Model):
    name = models.CharField(max_length=150)
    department = models.ForeignKey(
        "crm.Department",
        on_delete=models.CASCADE,
        related_name="roles"
    )

    def __str__(self):
        return f"{self.name} ({self.department.name})"
