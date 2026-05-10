# Landscape Gardening Platform

Backend Technical Assignment using:

* Django
* Django REST Framework
* AWS SAM
* AWS Lambda
* DynamoDB
* SNS
* SQS

---

# Architecture Flow

```mermaid
graph TD

A[Client App]
--> B[API Gateway]

B --> C[Appointment Service]
B --> D[Client Service]
B --> E[Team Service]
B --> F[Weather Service]
B --> G[Notification Service]

C --> H[(Appointments DB)]
D --> I[(Clients DB)]
E --> J[(Team DB)]

C --> K[SNS Topics]

K --> L[SQS Appointment Queue]
K --> M[SQS Weather Queue]
K --> N[SQS Reminder Queue]
K --> O[SQS Notification Queue]

L --> P[Appointment Processor Lambda]
M --> Q[Weather Processor Lambda]
N --> R[Reminder Processor Lambda]
O --> S[Notification Processor Lambda]
```

---

# Features

* Async scheduling
* Retry handling
* DLQ support
* Pagination
* Filtering
* Rate limiting
* Event-driven architecture
* Weather validation
* Team notifications

---

# API Endpoints

## Get Appointments

GET /api/appointments/

## Filter By Status

GET /api/appointments/?status=scheduled

## Filter By Date

GET /api/appointments/?start_date=2026-05-01T00:00:00

GET /api/appointments/?end_date=2026-05-30T00:00:00

---

# DynamoDB Query Examples

## Get Client Appointment History

```python
response = table.query(
    IndexName='client-date-index',
    KeyConditionExpression=
        Key('client_id').eq(client_id)
)
```

## Get Appointments By Date Range

```python
response = table.scan(
    FilterExpression=
        Attr('scheduled_date').between(
            start_date,
            end_date
        )
)
```

---

# Setup Instructions

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Tests

```bash
python -m pytest
```

## Run Coverage

```bash
python -m pytest --cov
```

## Build SAM Application

```bash
sam build
```

## Deploy SAM Application

```bash
sam deploy --guided
```

---

# SNS Topics

* appointment-created
* weather-alert
* reminder-due
* team-notification

---

# SQS Queues

* ReminderQueue
* ReminderDLQ
* AppointmentQueue
* WeatherQueue
* NotificationQueue

---

# Lambda Functions

* create-appointment
* check-weather
* send-reminder
* appointment-processor
* weather-processor
* reminder-processor
* notification-processor

---

# Error Handling

* Validation for missing client_id
* Retry support using SQS
* Dead Letter Queue support
* Exception logging using Python logging module

---

# Performance Optimizations

* Used select_related() to reduce N+1 queries
* Added pagination for API scalability
* Added throttling for rate limiting

---

# Scalability

* SNS fan-out architecture
* Lambda auto scaling
* SQS buffering
* DynamoDB on-demand scaling

---

# Security

* IAM least privilege access
* API throttling
* Input validation
* DLQ retry protection

---

# Monitoring

* CloudWatch Logs
* SQS queue monitoring
* DLQ monitoring
* Lambda execution metrics

---

# Testing

Unit tests implemented for:

* create appointment
* weather validation
* reminder processing

---

# Deployment Notes

The application was successfully validated locally using:

* sam build
* pytest
* pytest --cov

AWS deployment requires configured AWS credentials using:

```bash
aws configure
```

---
