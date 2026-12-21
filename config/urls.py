from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)


# Home API
def home(request):
    return JsonResponse({
        "project": "WorkforceHub HRMS",
        "status": "Backend Running Successfully",
        "message": "Welcome to WorkforceHub API"
    })


# Application URLs
urlpatterns = [

    # Home
    path('', home, name='home'),

    # Django Admin
    path('admin/', admin.site.urls),

    # JWT Authentication APIs
    path(
        'api/token/',
        TokenObtainPairView.as_view(),
        name='token_obtain_pair'
    ),

    path(
        'api/token/refresh/',
        TokenRefreshView.as_view(),
        name='token_refresh'
    ),

    # Employee Management API
    path('api/', include('employees.urls')),

    # Attendance Management API
    path('api/', include('attendance.urls')),

    # Leave Management API
    path('api/', include('leave_management.urls')),

]
