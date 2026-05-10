from rest_framework import serializers
from .models import Appointment


class AppointmentSerializer(serializers.ModelSerializer):

    client_name = serializers.CharField(
        source='client.name'
    )

    service_name = serializers.CharField(
        source='service.name'
    )

    class Meta:

        model = Appointment

        fields = [
            'id',
            'client_name',
            'service_name',
            'scheduled_date',
            'status'
        ]