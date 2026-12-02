# Serverless Resume API on AWS

A serverless REST API that provides professional resume information using AWS managed services.

## Project Overview

The Serverless Resume API is a cloud-native application designed to expose professional resume information through RESTful endpoints.

It uses Amazon API Gateway to handle HTTP requests, AWS Lambda for backend processing, and Amazon DynamoDB for structured data storage.

Resume information is maintained in a JSON file, loaded into DynamoDB by the Lambda function when the table is empty, and retrieved from DynamoDB for API responses.

The infrastructure is defined using AWS SAM (Serverless Application Model).

## Objectives

- Build a serverless REST API.
- Retrieve resume information through dedicated endpoints.
- Store resume data in Amazon DynamoDB.
- Implement backend logic using Python and AWS Lambda.
- Secure API endpoints using API keys.
- Configure API usage plans and throttling.
- Define infrastructure using AWS SAM and CloudFormation.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend development |
| AWS Lambda | Serverless execution |
| Amazon API Gateway | REST API management |
| Amazon DynamoDB | NoSQL database |
| JSON | Resume data format |
| AWS SAM | Infrastructure as Code |
| AWS CloudFormation | Infrastructure provisioning |
| Boto3 | AWS SDK for Python |
| Git and GitHub | Version control |

## Architecture

Client → Amazon API Gateway → AWS Lambda → Amazon DynamoDB

Resume data initialization:

`resume.json` → AWS Lambda → Amazon DynamoDB

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/resume/personal` | Retrieve personal information |
| GET | `/resume/experience` | Retrieve work experience |
| GET | `/resume/education` | Retrieve education details |
| GET | `/resume/skills` | Retrieve technical skills |

All endpoints require an API key.

## Database Design

**DynamoDB Table:** `ServerlessResumeData`

| Attribute | Type | Description |
|---|---|---|
| PK | String | Partition key |
| SK | String | Sort key |
| data | Map | Resume information |

The partition key uses `RESUME`, while the sort key identifies individual resume sections and records.

Examples:

- `PERSONAL`
- `SKILLS`
- `EXPERIENCE#0001`
- `EDUCATION#0001`

## Project Structure

```text
Serverless-Resume-API/
│
├── src/
│   ├── lambda_function.py
│   ├── resume.json
│   └── requirements.txt
│
├── template.yaml
├── requirements.txt
├── README.md
└── .gitignore
```

## Security and API Management

- API key-based access control.
- API Gateway usage plan.
- Request throttling.
- Monthly request quota.
- IAM permissions for DynamoDB access.

The configured usage plan specifies:

- Rate limit: 5 requests per second.
- Burst limit: 10 requests.
- Monthly quota: 1,000 requests.

## Infrastructure as Code

AWS SAM is used to define the application infrastructure, including:

- AWS Lambda function.
- API Gateway REST API.
- DynamoDB table.
- IAM permissions.
- API key and usage plan configuration.

The infrastructure template is maintained in `template.yaml`.

## Testing

Local source-file validation has been performed.

After AWS deployment, the API will be tested using HTTP GET requests with a valid API key.

Testing will verify:

- Successful retrieval of each resume section.
- Correct JSON response structure.
- API key enforcement.
- Handling of invalid endpoints.
- DynamoDB data retrieval.

## Project Status

- Source code prepared.
- Resume JSON file created and validated.
- AWS SAM infrastructure template prepared.
- Python syntax validation completed.
- JSON validation completed.
- AWS deployment pending.
- Live API endpoint testing pending.

## Learning Outcomes

- Understanding serverless architecture.
- Integrating AWS managed services.
- Building RESTful APIs.
- Working with DynamoDB partition and sort keys.
- Implementing API access control and throttling.
- Defining cloud infrastructure as code.

## Author

**Your Full Name**

GitHub: https://github.com/Pranay-C-Rane

---

*This project was developed as part of the EdQuest cloud computing assignment.*
