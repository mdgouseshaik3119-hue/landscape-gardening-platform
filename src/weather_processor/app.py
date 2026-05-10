import json
import logging

logger = logging.getLogger()

logger.setLevel(logging.INFO)


BAD_WEATHER = [
    'storm',
    'heavy_rain',
    'snow'
]


def lambda_handler(event, context):

    try:

        logger.info(event)

        weather = 'storm'

        if weather in BAD_WEATHER:

            return {

                'statusCode': 400,

                'body': json.dumps({
                    'message': 'Bad weather'
                })
            }

        return {

            'statusCode': 200,

            'body': json.dumps({
                'message': 'Weather OK'
            })
        }

    except Exception as ex:

        logger.error(str(ex))

        raise ex