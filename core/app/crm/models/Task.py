from django.db import models

class Task(models.Model):

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    department = models.ForeignKey(
        "crm.Department",
        on_delete=models.CASCADE
    )

    assigned_to = models.ForeignKey(
        "crm.Employee",
        on_delete=models.CASCADE,
        related_name="tasks"
    )

    created_by = models.ForeignKey(
        "crm.Employee",
        on_delete=models.CASCADE,
        related_name="created_tasks"
    )

    is_accounting_related = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
