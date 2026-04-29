import json
import re

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

def response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*"
        },
        "body": json.dumps(body)
    }

def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body") or "{}")

        name = body.get("name", "").strip()
        email = body.get("email", "").strip()
        message = body.get("message", "").strip()

        if not name or not email or not message:
            return response(400, {"error": "Name, email, and message are required"})

        if not EMAIL_PATTERN.match(email):
            return response(400, {"error": "Valid email is required"})

        print({
            "name": name,
            "email": email,
            "message": message
        })

        return response(200, {"message": "Submission received"})

    except Exception as exc:
        print(f"Error: {exc}")
        return response(500, {"error": "Internal server error"})
