from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import LeaveRequest
from .serializers import LeaveSerializer


class LeaveViewSet(viewsets.ModelViewSet):

    queryset = LeaveRequest.objects.select_related(
        'employee'
    ).all()

    serializer_class = LeaveSerializer

    permission_classes = [IsAuthenticated]