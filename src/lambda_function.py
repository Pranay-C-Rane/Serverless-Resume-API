import json
import os
from pathlib import Path

import boto3
from boto3.dynamodb.conditions import Key

TABLE_NAME = os.environ["RESUME_TABLE"]
DATA_FILE = Path(__file__).with_name("resume.json")

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(TABLE_NAME)

# Load the JSON file bundled with the Lambda deployment.
with DATA_FILE.open("r", encoding="utf-8") as file:
    RESUME_DATA = json.load(file)


def seed_table_from_json():
    """Populate DynamoDB from resume.json when the table is empty."""
    response = table.query(
        KeyConditionExpression=Key("PK").eq("RESUME"),
        Limit=1
    )

    if response.get("Items"):
        return

    records = [
        {"PK": "RESUME", "SK": "PERSONAL", "data": RESUME_DATA.get("personal", {})},
        {"PK": "RESUME", "SK": "SKILLS", "data": RESUME_DATA.get("skills", {})},
    ]

    for category in ("experience", "education"):
        for index, item in enumerate(RESUME_DATA.get(category, []), start=1):
            records.append({
                "PK": "RESUME",
                "SK": f"{category.upper()}#{index:04d}",
                "data": item
            })

    with table.batch_writer() as batch:
        for record in records:
            batch.put_item(Item=record)


def get_resume_section(section):
    """Read one resume section from DynamoDB."""
    if section in ("personal", "skills"):
        response = table.get_item(
            Key={"PK": "RESUME", "SK": section.upper()}
        )
        item = response.get("Item")
        return item.get("data") if item else None

    if section in ("experience", "education"):
        response = table.query(
            KeyConditionExpression=(
                Key("PK").eq("RESUME") &
                Key("SK").begins_with(f"{section.upper()}#")
            )
        )
        items = response.get("Items", [])
        items.sort(key=lambda item: item["SK"])
        return [item["data"] for item in items]

    return None


def lambda_handler(event, context):
    """Handle GET /resume/{section} requests from API Gateway."""
    try:
        seed_table_from_json()

        path = event.get("path", event.get("rawPath", "/"))
        section = path.rstrip("/").split("/")[-1].lower()

        allowed_sections = {"personal", "experience", "education", "skills"}

        if section not in allowed_sections:
            return response(404, {
                "message": "Endpoint not found",
                "available_endpoints": [
                    "/resume/personal",
                    "/resume/experience",
                    "/resume/education",
                    "/resume/skills"
                ]
            })

        if event.get("httpMethod", "GET") != "GET":
            return response(405, {"message": "Method not allowed"})

        data = get_resume_section(section)

        if data is None:
            return response(404, {"message": "Resume section not found"})

        return response(200, {
            "section": section,
            "data": data
        })

    except Exception:
        # Detailed exception information is intentionally not returned to clients.
        print("An error occurred while processing the resume API request.")
        return response(500, {"message": "Internal server error"})


def response(status_code, body):
    """Build a response compatible with API Gateway REST API proxy integration."""
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*"
        },
        "body": json.dumps(body, ensure_ascii=False, default=str)
    }
