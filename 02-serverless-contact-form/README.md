# Serverless Contact Form

## Overview

This project is a static contact form that sends user submissions to an AWS Lambda backend through API Gateway.

## Business Problem

A personal website or small business site often needs a simple way to collect messages without maintaining a backend server. This project uses AWS managed services to process form submissions in a lightweight, scalable way.

## AWS Services Used

- **Amazon S3**: Hosts the static website
- **Amazon API Gateway**: Provides the public REST endpoint
- **AWS Lambda**: Processes form submissions
- **CloudWatch**: Logs submissions and errors
- **IAM**: Limits Lambda permissions

## Architecture

Static website → API Gateway POST endpoint → Lambda → CloudWatch logs

## Reliability and Security Considerations

- API Gateway provides a controlled entry point for frontend requests.
- Lambda includes basic input validation.
- CloudWatch logs support troubleshooting.
- IAM roles should follow least privilege.
- Environment variables can be used for configuration instead of hardcoding values.

## Future Improvements

- Store submissions in DynamoDB
- Send notifications through Amazon SES
- Add CAPTCHA or rate limiting
- Add infrastructure as code
