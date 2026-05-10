from rest_framework.generics import ListAPIView
from rest_framework.exceptions import ValidationError

from django.utils.dateparse import parse_datetime

from .models import Appointment
from .serializers import AppointmentSerializer
from .pagination import AppointmentPagination
from .throttling import AppointmentThrottle


class AppointmentListAPIView(ListAPIView):

    serializer_class = AppointmentSerializer

    pagination_class = AppointmentPagination

    throttle_classes = [AppointmentThrottle]

    def get_queryset(self):

        queryset = (
            Appointment.objects
            .select_related('client', 'service')
        )

        status_param = self.request.GET.get('status')

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if status_param:

            queryset = queryset.filter(
                status=status_param
            )

        if start_date:

            parsed_start = parse_datetime(start_date)

            if not parsed_start:
                raise ValidationError(
                    'Invalid start_date'
                )

            queryset = queryset.filter(
                scheduled_date__gte=parsed_start
            )

        if end_date:

            parsed_end = parse_datetime(end_date)

            if not parsed_end:
                raise ValidationError(
                    'Invalid end_date'
                )

            queryset = queryset.filter(
                scheduled_date__lte=parsed_end
            )

        return queryset