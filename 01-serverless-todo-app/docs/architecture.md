# Architecture Notes

## Request Flow

1. The user opens the static website hosted in S3.
2. The frontend sends HTTP requests to API Gateway.
3. API Gateway routes requests to Lambda.
4. Lambda reads from or writes to DynamoDB.
5. Lambda returns a structured JSON response through API Gateway.

## Why Serverless?

A serverless design is appropriate for this project because traffic is expected to be lightweight and variable. Lambda and DynamoDB reduce the need to provision or manage servers while still supporting scalable request handling.
