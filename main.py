from typing import Annotated

from fastapi import FastAPI, Path, Query
from pydantic import BaseModel, Field

app = FastAPI(
    title="FastAPI Fundamentals Lab",
    description="Turn validated HTTP input into a personalized JSON greeting.",
    version="1.0.0",
)


class GreetingRequest(BaseModel):
    greeting: str = Field(min_length=1, max_length=40, examples=["Hello"])


class GreetingResponse(BaseModel):
    message: str


@app.post("/greetings/{name}", response_model=GreetingResponse)
def create_greeting(
    name: Annotated[str, Path(min_length=1, max_length=50)],
    body: GreetingRequest,
    uppercase: Annotated[bool, Query(description="Uppercase the entire message")] = False,
) -> GreetingResponse:
    """Compose a greeting without storing any data."""
    # FastAPI validates the path, query, and body before this function runs.
    message = f"{body.greeting}, {name}!"
    if uppercase:
        message = message.upper()
    return GreetingResponse(message=message)
