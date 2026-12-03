# Good practices when building FastAPI APIs

These practices extend beyond the greeting Lab. Each is useful when the problem it addresses appears; they are not a requirement to add infrastructure to every small application.

## Make the contract explicit at the boundary

Declare the meaning and limits of inputs where FastAPI can validate and document them. A search limit should have a sensible default and an upper bound; an item creation body should name its fields. This makes rejected requests understandable to both clients and maintainers. `Annotated` with `Query` or `Path`, and Pydantic `Field`, let constraints sit beside their types. The Lab applies string-length constraints and a boolean query option. See [parameter validation](https://fastapi.tiangolo.com/tutorial/query-params-str-validations/).

Decide whether normalization belongs in the interface. For a person's name, trimming surrounding spaces might be appropriate; for an opaque token, changing whitespace can corrupt its meaning. Likewise, choose deliberately whether unknown body fields should be rejected or ignored. The Lab retains Pydantic's default extra-field behavior and documents it. See [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/).

## Separate public data from internal data

Use distinct input and output models when their responsibilities differ. For example, an account request may contain credentials, an internal record may contain a password hash, and the public response may contain only an identifier and display name. Returning the internal object without a deliberate response contract risks exposing fields added later. The Lab's two small models establish the distinction even though neither contains private data. See [response models](https://fastapi.tiangolo.com/tutorial/response-model/).

## Preserve useful error meaning

Clients need to distinguish malformed input, missing resources, and failed server work. Keep framework validation for structural errors, and use deliberate HTTP errors for expected domain outcomes. For example, a missing catalog item should not look like a successful empty item. Avoid catching every exception and replacing it with the same client error; that obscures bugs and can prompt clients to retry incorrectly. See [error handling](https://fastapi.tiangolo.com/tutorial/handling-errors/).

In tests, assert both status and meaningful response fields. A `200` alone cannot establish that a calculation is correct. For validation, assert the failing input location rather than an entire human-readable message that might change with library versions. This Lab checks responses, input boundaries, and error locations through TestClient. See [testing](https://fastapi.tiangolo.com/tutorial/testing/).

## Share request concerns through dependencies

Use dependencies when several operations need a common value or check, such as user identity or a database session. This exposes the requirement in the endpoint signature and gives tests a place to substitute a controlled implementation. Keep the dependency's responsibility narrow; an identity dependency should not quietly perform unrelated writes. Dependencies that own request resources can use `yield` and cleanup logic. No shared resource is needed by the greeting, so the Lab does not add one. See [dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/).

Application-wide resources have a different lifetime. A shared client pool or loaded model may belong in lifespan initialization and cleanup, rather than in module import side effects or repeated per-request initialization. This makes startup failure and shutdown behavior visible. See [lifespan events](https://fastapi.tiangolo.com/advanced/events/).

## Choose execution based on the work

Use asynchronous calls for operations that can yield while waiting, and avoid blocking calls inside an asynchronous handler. Ordinary `def` handlers can accommodate synchronous libraries through the framework's thread pool, but that pool is finite. Expensive CPU work may need another process or a job system. Measure the actual workload before choosing a concurrency strategy. The Lab uses ordinary `def` for a tiny string transformation; it makes no throughput claim. See [FastAPI concurrency](https://fastapi.tiangolo.com/async/).

## Grow structure and access controls intentionally

Group related routes with `APIRouter` when the application becomes difficult to navigate. Keep domain behavior understandable without forcing every small function into a separate architectural layer. A one-operation Lab remains clearer in one module. See [larger applications](https://fastapi.tiangolo.com/tutorial/bigger-applications/).

For an API that handles user-owned data, distinguish authentication (who is calling) from authorization (what that caller may do). Neither input validation nor a generated schema establishes access rights. Apply checks to the resource being accessed and avoid returning secrets. See [security tools](https://fastapi.tiangolo.com/tutorial/security/). The Lab binds to loopback and has no authentication; extending it into a shared service changes the requirements.

Finally, record versions and verify the commands you document. A passing in-process test and a successful server request answer different questions. This Lab includes both types of evidence and states what remains unverified, so another learner can reproduce the exercise without confusing a plan with an observed result.
