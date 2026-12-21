from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from django.utils import timezone

from .models import Attendance
from .serializers import AttendanceSerializer


class AttendanceViewSet(viewsets.ModelViewSet):

    queryset = Attendance.objects.all().order_by('-date')
    serializer_class = AttendanceSerializer
    permission_classes = [IsAuthenticated]

    # Check In
    @action(detail=False, methods=['post'])
    def check_in(self, request):

        employee_id = request.data.get('employee')
        today = timezone.localdate()
        current_time = timezone.localtime().time()

        if not employee_id:
            return Response(
                {'error': 'Employee ID is required'},
                status=status.HTTP_400_BAD_REQUEST
            )

        attendance, created = Attendance.objects.get_or_create(
            employee_id=employee_id,
            date=today,
            defaults={
                'check_in': current_time,
                'status': 'PRESENT'
            }
        )

        if not created:
            if attendance.check_in:
                return Response(
                    {'error': 'Already checked in today'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            attendance.check_in = current_time
            attendance.save()

        return Response(
            AttendanceSerializer(attendance).data,
            status=status.HTTP_200_OK
        )

    # Check Out
    @action(detail=False, methods=['post'])
    def check_out(self, request):

        employee_id = request.data.get('employee')
        today = timezone.localdate()
        current_time = timezone.localtime().time()

        try:
            attendance = Attendance.objects.get(
                employee_id=employee_id,
                date=today
            )

        except Attendance.DoesNotExist:
            return Response(
                {'error': 'Please check in first'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if attendance.check_out:
            return Response(
                {'error': 'Already checked out today'},
                status=status.HTTP_400_BAD_REQUEST
            )

        attendance.check_out = current_time
        attendance.save()

        return Response(
            AttendanceSerializer(attendance).data,
            status=status.HTTP_200_OK
        )

    # Attendance History
    @action(detail=False, methods=['get'])
    def history(self, request):

        date = request.query_params.get('date')

        attendance = self.queryset

        if date:
            attendance = attendance.filter(date=date)

        serializer = self.get_serializer(attendance, many=True)

        return Response(serializer.data)