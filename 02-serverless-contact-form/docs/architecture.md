# Architecture Notes

## Request Flow

1. User submits the contact form from the static website.
2. The browser sends a POST request to API Gateway.
3. API Gateway invokes Lambda.
4. Lambda validates the form fields.
5. Lambda logs the submission and returns a response.

## Improvement Path

For a production version, submissions should be stored in DynamoDB or sent through Amazon SES instead of only being logged.
