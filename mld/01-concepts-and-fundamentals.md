# FastAPI: concepts and fundamentals

## What problem does it solve?

An API gives another program a defined way to ask your program to do work. An HTTP API receives a method, a URL, headers, and sometimes a body; it returns a status code, headers, and content. FastAPI connects that external protocol to ordinary Python functions. It is especially useful when the interface is structured data rather than a rendered web page.

Consider a service that calculates a shipping estimate. The client submits destination and parcel information; the service validates them, calculates a result, and returns JSON. FastAPI provides the HTTP boundary. The shipping rules remain your Python code. This Lab uses a greeting to expose the same boundary without introducing a second domain to learn.

## The cooperating components

**Uvicorn** accepts network connections and serves an ASGI application. ASGI is the interface between the server and Python web application, allowing asynchronous communication. **FastAPI** registers operations, identifies inputs, and prepares responses. **Starlette** supplies underlying web components. **Pydantic** provides models for validating and representing data. Your function implements the requested behavior. These are distinct responsibilities, even when a dependency installer brings several packages in together. See the [FastAPI project](https://github.com/fastapi/fastapi) and [Starlette project](https://github.com/Kludex/starlette).

Running a Python file that merely declares `app = FastAPI()` does not by itself open an HTTP listener. A server must load that object. In this Lab, Uvicorn loads `main:app`; the host and port determine where clients connect. See [Uvicorn settings](https://uvicorn.dev/settings/).

## Operations and input locations

A path operation combines an HTTP method and a URL pattern with a Python function. `GET /products/{product_id}` and `DELETE /products/{product_id}` are different operations. Decorators such as `@app.get(...)` register those relationships; the function name is not the URL. A path parameter identifies a value embedded in the URL. FastAPI matches route declarations in order, so fixed paths such as `/users/me` should precede a competing `/users/{user_id}`. See [path parameters](https://fastapi.tiangolo.com/tutorial/path-params/).

Query parameters follow `?` and typically control filtering or presentation. A JSON request body carries structured data. Headers carry metadata, such as content type or credentials. Choosing an input location is an API design decision: use URLs for identifiers and simple options, and bodies for structured submissions. In the Lab, `name` is in the path, `uppercase` is a query option, and `greeting` is a body field.

## Types become a runtime contract

Python annotations normally describe intended types without enforcing them on arbitrary function calls. FastAPI inspects endpoint declarations and performs validation at the HTTP boundary. A Pydantic model describes named fields and constraints. Successfully validated data reaches the function in a usable form; invalid request data receives a structured `422` response by default.

Validation can include conversion. For example, URL text representing a boolean becomes a Python `bool`. This does not mean every type is accepted or that all validation is strict. Decide whether coercion is desirable for each interface. Pydantic also ignores extra model fields by default unless configured otherwise. See [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/).

Shape validation is separate from business rules. A correctly typed product identifier might refer to nothing. A nonempty password might still be wrong. FastAPI cannot infer authorization, uniqueness, or database existence from annotations. The Lab deliberately checks only string lengths and a boolean; it does not interpret the meaning of a greeting.

## Responses, errors, and schemas

A response model describes the public output: it supports validation, serialization, and filtering. Separate input and output models help avoid accidentally returning private fields. A broken response contract indicates a server-side problem, unlike invalid input supplied by a client. See [response models](https://fastapi.tiangolo.com/tutorial/response-model/).

Status codes are part of that interface. In this Lab, `200` means a greeting was produced, `422` means request validation failed, `404` means no route matched, and `405` means the path exists but the method is unsupported. A resource-oriented service can also deliberately raise an HTTP error, such as `404` for an unknown record. See [error handling](https://fastapi.tiangolo.com/tutorial/handling-errors/).

FastAPI generates an OpenAPI document describing the operations and their data. Swagger UI reads that document to offer an interactive client at `/docs`. Documentation generation does not prove the implementation is correct; it makes the declared interface inspectable. The Lab tests its schema as well as its responses. See [first steps and OpenAPI](https://fastapi.tiangolo.com/tutorial/first-steps/).

## Execution and growth

Use `async def` when the operation awaits compatible asynchronous I/O. Ordinary `def` endpoints are run in a thread pool by FastAPI. Neither choice makes CPU-intensive work disappear. A helper called directly follows normal Python execution; it is not automatically moved into a thread pool. See [concurrency](https://fastapi.tiangolo.com/async/).

As a service grows, dependencies can supply shared request concerns, routers can group related operations, and lifespan management can initialize and close application resources. A typical workflow is to design a contract, implement a small operation, inspect its schema, exercise success and failure, then add infrastructure only when the use case requires it. This Lab stops after that first verified boundary. Databases, authentication, deployment orchestration, and background workers are additional systems, not prerequisites for understanding FastAPI.
