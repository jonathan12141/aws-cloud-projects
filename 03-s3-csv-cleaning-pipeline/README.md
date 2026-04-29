# S3 CSV Cleaning Pipeline

## Overview

This project demonstrates a simple data cleaning workflow using Python and an AWS S3-style raw/clean data structure.

The goal is to show how raw CSV data can be validated, cleaned, standardized, and prepared for downstream analysis.

## Business Problem

Data teams often receive messy files with inconsistent column names, missing values, duplicate rows, and invalid numeric fields. A cleaning pipeline improves data quality and makes the dataset more reliable for analysis, dashboards, or machine learning.

## AWS Services and Tools

- **Amazon S3**: Raw and cleaned data storage
- **Python**: Cleaning and transformation logic
- **pandas**: Data manipulation
- **CloudShell or local terminal**: Script execution
- **IAM**: Controlled access to S3 buckets

## Suggested S3 Structure

```text
s3://project-raw-data/input/
s3://project-clean-data/output/
```

## Data Quality Checks

- Standardize column names
- Remove duplicate rows
- Strip extra whitespace
- Handle missing values
- Validate numeric fields
- Export cleaned CSV

## Future Improvements

- Trigger the cleaning script automatically with Lambda
- Add schema validation
- Add CloudWatch logging
- Add unit tests for data quality rules
- Use AWS Glue for larger datasets
