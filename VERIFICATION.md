# Verification record

Verified on **2026-12-01** in the user's local macOS environment, using Python **3.13.5** and the versions in `requirements.txt`. Dependencies were installed by the user before implementation. The agent installed no packages.

## Observed checks

| Check | Observed result |
| --- | --- |
| `.venv/bin/python -m pip check` | `No broken requirements found.` |
| `.venv/bin/python -m unittest -v` | All 8 tests passed. |
| `.venv/bin/python -m uvicorn main:app --host 127.0.0.1 --port 8000` | Application startup completed and the local listener started. |
| POST `/greetings/Ada` with `{"greeting":"Hello"}` | `200`, `{"message":"Hello, Ada!"}` |
| Same request with `?uppercase=true` | `200`, `{"message":"HELLO, ADA!"}` |
| Same uppercase request with `{"greeting":""}` | `422`, error type `string_too_short`, location `["body","greeting"]` |
| GET `/docs` | `200`; returned HTML includes the Swagger UI integration. |
| GET `/openapi.json` | `200`; parsed JSON contains the sole application operation `/greetings/{name}` and the greeting length constraint. |
| Ctrl+C in the server session | Graceful application shutdown completed; server process exited with code 0. |
| Markdown checks | All 8 required guides exist, code fences are balanced, and local file links resolve. |
| Reference links | Official URLs in guides 04 and 05 were retrieved; the obsolete Uvicorn URL timeout and the working replacement are documented in guide 04. |

The live requests used `curl` against the running Uvicorn process, separately from the in-process tests. The agent sandbox initially blocked opening the port and connecting to it. Those commands were rerun with approved elevated access and succeeded.

The test suite also checks an invalid boolean, missing/empty/overlong/non-string greeting values, accepted maximum lengths, an overlong path name, `404`/`405` routing behavior, and the declared request and response schema.

## Known limits

- Starlette 1.10.0 emits a deprecation warning for its HTTPX-backed TestClient, recommending HTTPX2. The existing HTTPX 0.29.0 integration passed all tests. No replacement package was installed, and the warning was not suppressed.
- Swagger UI's HTML endpoint was checked, but browser rendering, CDN asset loading, and clicking **Try it out** were not verified. The README's browser instructions are learner steps; equivalent HTTP requests were verified with curl.
- A fresh install from the version snapshot was not performed. The verified environment is the user's existing `.venv`.
- General tutorial snippets and proposed iterations were not deployed. They are explicitly labeled as illustrative or future work.
- No performance, public deployment, authentication, persistence, or multi-worker behavior is claimed. The scope is a local, stateless request/validation/response exercise.

The server was stopped after verification. Start it using the README when you want to run the exercise.
