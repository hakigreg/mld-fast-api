# Essential documentation

These official pages were successfully retrieved on **2026-12-01**. Some documentation describes newer capabilities than a particular installed version; this Lab's observed behavior is recorded separately in [verification](../VERIFICATION.md).

| Starting point | What to learn there |
| --- | --- |
| [FastAPI: first steps](https://fastapi.tiangolo.com/tutorial/first-steps/) | Application objects, operations, OpenAPI, and interactive documentation. |
| [Path parameters](https://fastapi.tiangolo.com/tutorial/path-params/) | URL matching, type declarations, validation, and route ordering. |
| [Query parameters](https://fastapi.tiangolo.com/tutorial/query-params/) | Defaults, required values, and conversion of URL text. |
| [Request bodies](https://fastapi.tiangolo.com/tutorial/body/) | Mapping JSON data to Pydantic models. |
| [Body fields](https://fastapi.tiangolo.com/tutorial/body-fields/) | Declaring field constraints and schema metadata. |
| [Response models](https://fastapi.tiangolo.com/tutorial/response-model/) | Controlling the public output contract. |
| [Handling errors](https://fastapi.tiangolo.com/tutorial/handling-errors/) | Distinguishing validation failures from deliberate HTTP errors. |
| [Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/) | Sharing request-scoped logic without duplicating it in each handler. |
| [Testing](https://fastapi.tiangolo.com/tutorial/testing/) | Exercising the API through TestClient. |
| [Concurrency](https://fastapi.tiangolo.com/async/) | Understanding when asynchronous I/O helps and how ordinary functions execute. |
| [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/) | Validation, conversion, and model configuration; the URL currently redirects to Pydantic's documentation host. |
| [Uvicorn settings](https://uvicorn.dev/settings/) | Application loading, binding, development reload, and server options. |

Read the first five while studying the tutorial. Consult the remaining pages when their concerns arise. The older `www.uvicorn.org/settings/` URL timed out during checking; the `uvicorn.dev` link above was successfully verified.
