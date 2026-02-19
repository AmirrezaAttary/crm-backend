from django.db import models

class Activity(models.Model):

    ACTIVITY_TYPE = (
        ("call", "Call"),
        ("meeting", "Meeting"),
        ("note", "Note"),
        ("task", "Task"),
    )

    customer = models.ForeignKey(
        "crm.Customer",
        on_delete=models.CASCADE,
        related_name="activities"
    )

    employee = models.ForeignKey(
        "crm.Employee",
        on_delete=models.CASCADE
    )

    type = models.CharField(max_length=20, choices=ACTIVITY_TYPE)
    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.type} - {self.customer}"
