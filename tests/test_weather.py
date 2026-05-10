from src.check_weather.app import lambda_handler


def test_weather():

    response = lambda_handler({}, None)

    assert response['statusCode'] == 200