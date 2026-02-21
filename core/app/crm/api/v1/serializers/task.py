from rest_framework import serializers
from ....models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = [
            "id",
            "title",
            "description",
            "department",
            "assigned_to",
            "created_by",
            "is_accounting_related",
            "created_at",
        ]