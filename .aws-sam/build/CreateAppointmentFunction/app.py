import json
import uuid
import logging

logger = logging.getLogger()

logger.setLevel(logging.INFO)


def lambda_handler(event, context):

    try:

        logger.info(event)

        body = json.loads(event['body'])

        if not body.get('client_id'):

            return {

                'statusCode': 400,

                'body': json.dumps({
                    'error': 'client_id required'
                })
            }

        appointment = {

            'appointment_id': str(uuid.uuid4()),

            'client_id': body.get('client_id'),

            'status': 'scheduled'
        }

        logger.info(appointment)

        return {

            'statusCode': 201,

            'body': json.dumps(appointment)
        }

    except Exception as ex:

        logger.error(str(ex))

        return {

            'statusCode': 500,

            'body': json.dumps({
                'error': str(ex)
            })
        }