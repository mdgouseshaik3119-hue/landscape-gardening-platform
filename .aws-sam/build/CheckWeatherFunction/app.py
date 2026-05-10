import json


BAD_WEATHER = [
    'storm',
    'heavy_rain',
    'snow'
]


def lambda_handler(event, context):

    weather = 'sunny'

    if weather in BAD_WEATHER:

        return {
            'statusCode': 400,
            'body': json.dumps({
                'allowed': False
            })
        }

    return {
        'statusCode': 200,
        'body': json.dumps({
            'allowed': True,
            'weather': weather
        })
    }