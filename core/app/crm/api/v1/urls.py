from rest_framework.routers import DefaultRouter
from . import views


router = DefaultRouter()
router.register(r'activities', views.ActivityViewSet, basename='activity')
router.register(r'attendance', views.AttendanceViewSet, basename='attendance')
router.register(r'companies', views.CompanyViewSet, basename='company')
router.register(r'customers', views.CustomerViewSet, basename='customer')
router.register(r'department', views.DepartmentViewSet, basename='department')
router.register(r'employees', views.EmployeeViewSet, basename='employee')
router.register(r'roles', views.RoleViewSet, basename='role')
router.register(r'tasks', views.TaskViewSet, basename='task')
urlpatterns = router.urls