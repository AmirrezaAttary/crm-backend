from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Employee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    department = models.ForeignKey(
        "crm.Department",
        on_delete=models.SET_NULL,
        null=True
    )

    role = models.ForeignKey(
        "crm.Role",
        on_delete=models.SET_NULL,
        null=True
    )

    manager = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="team_members"
    )

    phone = models.CharField(max_length=15, blank=True)

    def __str__(self):
        return self.user.phone_number

    def is_sales(self):
        return self.department.name == "Sales"

    def is_accounting(self):
        return self.department.name == "Accounting"
