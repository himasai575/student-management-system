from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('students', views.StudentViewSet, basename='student-api')

urlpatterns = [
    path('', views.student_list, name='home'),

    path('register/', views.register_student, name='register_student'),
    path('students/', views.student_list, name='student_list'),
    path('edit/<int:id>/', views.edit_student, name='edit_student'),
    path('delete/<int:id>/', views.delete_student, name='delete_student'),

    path('api/', include(router.urls)),
]