# Serverless To-Do App

## Overview

This project is a simple serverless to-do application that allows users to add, view, and delete tasks through a static frontend connected to AWS backend services.

The goal was to practice building a lightweight cloud-native application without managing servers.

## Business Problem

Many small applications need a simple way to store and retrieve user-generated data without requiring a full server setup. A serverless architecture is useful because it scales automatically, reduces operational overhead, and allows developers to focus on application logic.

## AWS Services Used

- **Amazon S3**: Hosts the static frontend
- **Amazon API Gateway**: Exposes REST API endpoints
- **AWS Lambda**: Handles backend application logic
- **Amazon DynamoDB**: Stores to-do items
- **IAM**: Controls permissions between Lambda and DynamoDB
- **CloudWatch**: Captures Lambda logs for debugging and monitoring

## Architecture

User browser → S3 static site → API Gateway → Lambda → DynamoDB

## Key Features

- Add a new task
- View existing tasks
- Delete a task
- Store task data in DynamoDB
- Use API Gateway as the frontend/backend communication layer

## Reliability and Security Considerations

- Lambda uses an IAM execution role with only the DynamoDB permissions it needs.
- DynamoDB provides managed, highly available storage.
- CloudWatch logs make it easier to debug API and backend issues.
- API Gateway separates external requests from backend logic.

## Future Improvements

- Add authentication with Amazon Cognito
- Add Terraform or CloudFormation for repeatable deployment
- Add input validation and stronger error handling
- Add a CI/CD pipeline with GitHub Actions
