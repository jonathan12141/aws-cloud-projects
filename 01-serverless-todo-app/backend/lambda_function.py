import json
import os
import uuid
import boto3
from decimal import Decimal

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.environ.get("TABLE_NAME", "TodoItems"))

def response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "GET,POST,DELETE,OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type"
        },
        "body": json.dumps(body)
    }

def lambda_handler(event, context):
    method = event.get("httpMethod", "")

    try:
        if method == "GET":
            result = table.scan()
            return response(200, {"items": result.get("Items", [])})

        if method == "POST":
            body = json.loads(event.get("body") or "{}")
            task = body.get("task", "").strip()

            if not task:
                return response(400, {"error": "Task is required"})

            item = {
                "id": str(uuid.uuid4()),
                "task": task,
                "completed": False
            }

            table.put_item(Item=item)
            return response(201, item)

        if method == "DELETE":
            item_id = event.get("queryStringParameters", {}).get("id")

            if not item_id:
                return response(400, {"error": "id query parameter is required"})

            table.delete_item(Key={"id": item_id})
            return response(200, {"message": "Task deleted"})

        return response(405, {"error": "Method not allowed"})

    except Exception as exc:
        print(f"Error: {exc}")
        return response(500, {"error": "Internal server error"})
