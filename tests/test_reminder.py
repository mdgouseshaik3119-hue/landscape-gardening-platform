from src.send_reminder.app import lambda_handler


def test_reminder():

    response = lambda_handler({}, None)

    assert response['statusCode'] == 200