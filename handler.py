import json
import boto3

def send_email(event, context):
    try:
        # If body is a string, parse it
        body = event.get('body')
        if isinstance(body, str):
            body = json.loads(body)

        receiver_email = body.get('receiver_email')
        subject = body.get('subject')
        body_text = body.get('body_text')

        # Check required fields
        if not receiver_email or not subject or not body_text:
            return {
                "statusCode": 400,
                "body": json.dumps({"message": "Missing required fields"})
            }

        # Email sending code here
        # e.g., boto3.client('ses').send_email(...)

        return {
            "statusCode": 200,
            "body": json.dumps({"message": "Email sent successfully"})
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"message": str(e)})
        }
