import json
import argparse
import yaml
from fastapi import FastAPI
from fastapi.responses import JSONResponse
import uvicorn
from faker import Faker

app = FastAPI(title="Fast Mock Engine")
fake = Faker()

def load_spec(file_path):
    try:
        with open(file_path, 'r') as f:
            if file_path.endswith('.yaml') or file_path.endswith('.yml'):
                return yaml.safe_load(f)
            return json.load(f)
    except FileNotFoundError:
        return {}

def generate_mock_data(schema_type):
    if schema_type == "string":
        return fake.word()
    elif schema_type == "integer":
        return fake.random_int(min=1, max=100)
    elif schema_type == "boolean":
        return fake.boolean()
    return {"mocked": "data"}

@app.api_route("/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def catch_all(path: str):
    return JSONResponse(content={
        "status": "success",
        "endpoint": f"/{path}",
        "mock_response": generate_mock_data("string")
    })

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run Fast Mock Engine")
    parser.add_argument("--spec", default="openapi.yaml", help="Path to OpenAPI spec")
    parser.add_argument("--port", type=int, default=8000, help="Port to run on")
    args = parser.parse_args()
    
    print(f"Starting Fast Mock Engine on port {args.port}...")
    uvicorn.run(app, host="0.0.0.0", port=args.port)
