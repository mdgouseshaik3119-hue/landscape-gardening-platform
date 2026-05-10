from rest_framework.throttling import UserRateThrottle


class AppointmentThrottle(UserRateThrottle):

    rate = '50/min'