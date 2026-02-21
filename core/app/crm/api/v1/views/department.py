from rest_framework import viewsets
from ....models import Department
from ..serializers import DepartmentSerializers


class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializers