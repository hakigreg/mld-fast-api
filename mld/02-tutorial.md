# A general introduction to FastAPI

This tutorial teaches how to design and understand a FastAPI interface. It assumes basic Python functions, classes, and dictionaries, but no web framework experience. Examples in steps 1–8 are **illustrative fragments**, not additional routes installed in this Lab. The short experiment in step 9 uses the implemented, verified greeting endpoint. Project setup, run, and stop commands live in the [README](../README.md).

## 1. Begin with an HTTP contract

Before writing a handler, decide what a client can ask and what it should receive. Imagine a catalog: a client retrieves an item using `GET /items/7` and submits item data with `POST /items`. A request has a method, a path, optional query parameters, headers, and a possible body. A response has a status and content.

For each operation, write one valid request and one invalid request. This makes vague requirements concrete. For example, does an empty item name make sense? Is a quantity of zero allowed? An API contract includes those answers, not just the happy-path JSON.

## 2. Connect a function to a route

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}
```

The decorator registers a `GET` operation. The `{item_id}` placeholder is matched to the parameter of the same name. The `int` annotation tells FastAPI how to interpret incoming text. Predict the difference between `/items/7` and `/items/seven`: the first supplies an integer, while the second fails request validation. The returned dictionary is serialized into a JSON response. This example does not look up a real item; it only demonstrates routing. See [path parameters](https://fastapi.tiangolo.com/tutorial/path-params/).

A server such as Uvicorn loads the application object and listens for HTTP traffic. The declaration and the running server are separate parts of the system. Once a server is running, you can inspect `/docs` and `/openapi.json` to see the interface it exposes.

## 3. Separate identification from options

```python
@app.get("/items/{item_id}")
def read_item(item_id: int, include_details: bool = False):
    return {"item_id": item_id, "include_details": include_details}
```

This replaces the preceding illustrative route. `item_id` still comes from the path. `include_details` is a simple parameter absent from the path, so it becomes a query parameter. Its default makes it optional. The URL `/items/7?include_details=true` changes an option without changing the identified item.

Missing and null are different concepts. A parameter annotated `str | None` permits a null-like value in the relevant input context, but it needs a default such as `= None` to be omittable. Do not assume that a union alone means optional input. See [query parameters](https://fastapi.tiangolo.com/tutorial/query-params/).

## 4. Describe structured input with a model

```python
from pydantic import BaseModel, Field

class ItemInput(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    quantity: int = Field(ge=1, le=100)

@app.post("/items/preview")
def preview_item(item: ItemInput):
    return {"summary": f"{item.quantity} × {item.name}"}
```

A model parameter tells FastAPI to read structured body data. Send JSON with `Content-Type: application/json`. `{"name":"Notebook","quantity":2}` fits the declaration; a quantity of zero violates it. The function receives an `ItemInput` instance, so business code can use attributes rather than manually checking dictionary keys. See [request bodies](https://fastapi.tiangolo.com/tutorial/body/).

Constraints express the interface in one place. `Field` attaches model-field constraints; `Query` and `Path` attach parameter constraints. With `Annotated`, the underlying Python type remains visible beside its metadata. For example, `limit: Annotated[int, Query(ge=1, le=100)] = 20` describes a bounded query option. See [body fields](https://fastapi.tiangolo.com/tutorial/body-fields/) and [parameter validation](https://fastapi.tiangolo.com/tutorial/query-params-str-validations/).

## 5. Decide what leaves the service

```python
class ItemPreview(BaseModel):
    summary: str

@app.post("/items/preview", response_model=ItemPreview)
def preview_item(item: ItemInput) -> ItemPreview:
    return ItemPreview(summary=f"{item.quantity} × {item.name}")
```

This replaces the previous preview route. A declared response shape gives clients a stable expectation and prevents unrelated internal fields from becoming part of the public contract. Input and output need not be the same model. For instance, an account creation request might include a password, while its response must omit it. The preview operation returns `200` because it computes a result without creating a stored resource. See [response models](https://fastapi.tiangolo.com/tutorial/response-model/).

## 6. Treat failures as part of the interface

Read an error's location before changing code. A location beginning with `body` points to submitted JSON; `query` points to the query string; `path` points to a URL value. A `422` in the normal FastAPI validation path means the handler did not receive valid arguments.

Domain errors happen after that boundary. An integer identifier can be valid input but refer to a missing item. In that situation, code can `raise HTTPException(status_code=404, detail="Item not found")`. Raise it rather than returning an exception object. Unexpected failures should remain server errors, with useful server-side diagnostics, instead of being disguised as successful responses. See [error handling](https://fastapi.tiangolo.com/tutorial/handling-errors/).

## 7. Add shared concerns only when needed

When several operations need the same request context, use dependency injection: `Depends` asks FastAPI to resolve a callable and pass its result into the operation. A common example is supplying the current user after authentication. Dependencies can depend on other dependencies, making shared checks reusable. A dependency declaration is not itself proof that the checks are correct. See [dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/).

For a growing API, group related operations with `APIRouter` rather than keeping every endpoint in one module. Preserve a clear relationship between URL groups and code responsibilities. A tiny application can remain in one file; splitting it too early adds navigation without improving understanding. See [larger applications](https://fastapi.tiangolo.com/tutorial/bigger-applications/).

## 8. Match execution and tests to the behavior

An endpoint awaiting an asynchronous database or HTTP client can use `async def`. A synchronous library call does not become asynchronous merely because its enclosing function uses that keyword. Keep blocking work away from the event loop, and treat lengthy CPU work separately. See [async and await](https://fastapi.tiangolo.com/async/).

Use `TestClient` to exercise HTTP-shaped requests in-process and assert the status and response body. That verifies routing and validation, unlike calling the handler directly. Also test through a running server at least once: in-process tests cannot prove the listener starts or that the documented launch command works. See [testing](https://fastapi.tiangolo.com/tutorial/testing/).

## 9. Observe the same ideas in the Lab

Start the Lab with the [README run command](../README.md#run). Send the following request from another terminal:

```bash
curl -i -X POST 'http://127.0.0.1:8000/greetings/Ada' \
  -H 'Content-Type: application/json' -d '{"greeting":"Hello"}'
```

Expect `200` and `{"message":"Hello, Ada!"}`. Identify each input source: `Ada` is the path value, `greeting` is a model field, and the omitted query option uses its default.

Predict the outcome before making one change:

```bash
curl -i -X POST 'http://127.0.0.1:8000/greetings/Ada?uppercase=true' \
  -H 'Content-Type: application/json' -d '{"greeting":"Hello"}'
```

Expect `200` and `{"message":"HELLO, ADA!"}`. Keep that URL and change the JSON to `{"greeting":""}`. Expect `422` at `["body","greeting"]`, because the declared minimum length is one. These observations illustrate a general principle: change the input, trace its source and conversion, then determine whether validation or business code produced the outcome. Stop the server with Ctrl+C when finished.

The same reasoning applies to catalog APIs, form submissions, and service integrations. To check your understanding, explain why a well-typed item ID can still yield `404`, why a response model differs from a database table, and why an `async` function can still block. The answers depend on separating the interface, the domain logic, and the execution model.
