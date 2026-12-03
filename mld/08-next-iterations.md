# Small next iterations

These extensions are suggestions only; none is implemented or verified in the base Lab. Make one change, predict its effect, then test it before moving on. No extension authorizes automatic dependency installation.

1. **Tighten one constraint.** Change the greeting's maximum length from 40 to 10. Learn how declaration changes affect both validation and OpenAPI. Observe that an 11-character greeting now returns `422`, and update the boundary test accordingly.
2. **Reject unknown body fields.** Add `model_config = ConfigDict(extra="forbid")` to `GreetingRequest` and import `ConfigDict`. Learn the difference between tolerant and strict body shapes. Observe that an extra `greting` field produces an error instead of being silently ignored.
3. **Supply shared formatting through a dependency.** Introduce a `Depends` callable returning the greeting suffix, initially `!`. Learn dependency resolution and test overrides. Override it to return `.` and observe the changed response without changing the handler's formatting logic.
4. **Add a read operation.** Add `GET /greetings/example` returning one fixed `GreetingResponse`. Learn how HTTP methods and paths identify separate operations. Observe both operations in the schema and verify that the existing POST route still accepts `name="example"`.
5. **Group the greeting operations.** Move them to an `APIRouter` module while preserving their public URLs. Learn how application organization can change without changing the HTTP contract. Observe that the same API tests still pass.

After these, choose one broader direction—persistence, authentication, or asynchronous external I/O—as a separate learning goal. Each adds a new responsibility and deserves its own small, verifiable exercise.
