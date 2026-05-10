import json
import logging

logger = logging.getLogger()

logger.setLevel(logging.INFO)


def lambda_handler(event, context):

    try:

        logger.info(event)

        for record in event['Records']:

            body = json.loads(record['body'])

            logger.info(body)

        return {

            'statusCode': 200,

            'body': json.dumps({
                'message': 'Reminder processed'
            })
        }

    except Exception as ex:

        logger.error(str(ex))

        raise ex