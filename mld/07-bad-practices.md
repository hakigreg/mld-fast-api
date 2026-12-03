# Common FastAPI mistakes

## Treating every request as an unstructured dictionary

Manually extracting `payload["quantity"]` and converting it inside every handler duplicates parsing rules and can turn missing keys into server exceptions. It also leaves clients with a weaker generated contract. Use a request model when the body has a known structure, and reserve raw request access for cases that truly require it, such as checking a signed payload's original bytes. The Lab's greeting model rejects missing or invalid fields before its handler runs. See [request bodies](https://fastapi.tiangolo.com/tutorial/body/).

## Assuming types prove business correctness

An integer quantity can be negative unless constrained. A string of spaces can satisfy a length rule. A valid UUID does not prove the corresponding record exists or belongs to the caller. Confusing these layers leads to accepted requests that violate the application's rules. Add appropriate field constraints, then explicit domain and authorization checks where needed. The Lab's length-only validation intentionally accepts whitespace, demonstrating the boundary of what its declarations promise. See [field constraints](https://fastapi.tiangolo.com/tutorial/body-fields/).

## Using one model for every purpose

Reusing a database representation as both request and response can let clients submit server-controlled fields or expose internal fields in output. Separate models according to who controls each value and who is allowed to see it. An update contract also needs to distinguish an omitted field from a request to clear it. The Lab's request contains `greeting`; its response contains `message`, showing that input and output serve different purposes. See [response models](https://fastapi.tiangolo.com/tutorial/response-model/).

## Adding async without changing blocking work

An `async def` handler that performs a blocking wait can hold up other work on its event loop. The keyword does not rewrite a synchronous HTTP library or database driver. Use a compatible asynchronous client and await its operations, or choose an appropriate synchronous execution path. Long computations require their own capacity decisions. The Lab has no external I/O and does not present asynchronous syntax as a performance shortcut. See [concurrency and async](https://fastapi.tiangolo.com/async/).

## Calling the function and assuming the HTTP interface is tested

A direct Python call does not exercise route matching, query parsing, request validation, or response serialization. A function might return the right string while its route is registered under the wrong method. Use TestClient for the HTTP boundary and a live-server check for the documented launch path. The Lab checks method mismatch, invalid inputs, generated schema, and actual Uvicorn responses. See [testing](https://fastapi.tiangolo.com/tutorial/testing/).

## Returning success for every outcome

A response like `200 {"error":"not found"}` makes generic clients treat a failure as success. A blanket exception handler returning `400` can disguise server defects as client mistakes. Use meaningful status codes and preserve diagnostics. Also raise `HTTPException`; returning it as ordinary data does not express the intended control flow. See [handling errors](https://fastapi.tiangolo.com/tutorial/handling-errors/).

## Mistaking process memory for durable storage

A module-level dictionary may appear to work in a single local process, then lose its contents on restart or diverge between multiple workers. Treat in-memory examples as demonstrations with explicit limits. When records must survive, choose durable storage and manage transactions. The greeting Lab avoids this ambiguity by storing nothing. See the [database tutorial](https://fastapi.tiangolo.com/tutorial/sql-databases/) for an example with persistence.

The same distinction applies to background work. Scheduling an in-process background task is not a promise that a critical job will survive process failure and be retried. Use an appropriate job system when delivery guarantees matter. See [background tasks](https://fastapi.tiangolo.com/tutorial/background-tasks/).

## Confusing browser access rules with authorization

CORS configures which origins a browser may allow to read a response. It does not prevent arbitrary non-browser clients from contacting the API, nor does it establish which records a user may read. Adding permissive CORS to make a frontend work can obscure a missing authentication or authorization design. Configure browser origins deliberately and implement actual access checks separately. This Lab needs neither cross-origin browser integration nor credentials. See [CORS](https://fastapi.tiangolo.com/tutorial/cors/) and [security](https://fastapi.tiangolo.com/tutorial/security/).

## Expanding the project before the first behavior is understood

A database, container stack, elaborate router tree, and generic service layer can make a beginner spend more time tracing infrastructure than understanding an HTTP operation. Add a component when it teaches a needed concept or solves an observed problem. The Lab's single endpoint, two models, and small test suite provide a baseline for one change at a time. The next-iterations guide proposes those changes without claiming they already exist.
