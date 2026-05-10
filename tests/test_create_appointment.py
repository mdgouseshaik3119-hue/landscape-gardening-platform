from src.create_appointment.app import lambda_handler


def test_create():

    event = {

        'body': '{"client_id":"1"}'
    }

    response = lambda_handler(event, None)

    assert response['statusCode'] == 201