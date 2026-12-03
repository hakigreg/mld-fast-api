# FastAPI Fundamentals — Minimum Lab Deployment

Learn one fundamental behavior: **FastAPI turns a typed Python function into an HTTP endpoint with validated inputs and a documented JSON response.** This Lab composes a greeting; it does not store data or require a database.

The request travels through Uvicorn (the HTTP server), FastAPI (routing and parameter handling), Pydantic (data validation), and the endpoint function, then returns as JSON. The [general tutorial](mld/02-tutorial.md) teaches the technology; this README is the project runbook.

## Prerequisites and setup

Install Git, Python 3.13 (verified with 3.13.5), and `curl`. The commands below use a Bash-compatible shell on macOS or Linux. Internet access is needed to clone the repository and download dependencies; a browser is optional for exploring the API documentation.

Clone the repository and enter its directory:

```bash
git clone https://github.com/hakigreg/mld-fast-api.git
cd mld-fast-api
```

Create a virtual environment with Python 3.13, install the dependencies, and check their compatibility:

```bash
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
```

Run all subsequent Python commands from this project directory. They use the virtual environment's interpreter explicitly, so activation is not required. If you already cloned the repository, enter your existing checkout and start with environment setup.

`requirements.txt` pins the application and test dependencies, including FastAPI, Uvicorn, Pydantic, and HTTPX. It is a snapshot of the verified macOS environment, not a cross-platform or hash-verified lock. A complete fresh installation has not been verified; see the [verification record](VERIFICATION.md) for observed results and limitations.

## Run

In terminal 1, from the project directory:

```bash
.venv/bin/python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Wait for `Application startup complete`. `main:app` means the `app` object in `main.py`. Leave this terminal running. If port 8000 is occupied, choose another port and change the request URLs accordingly. Stop and restart after editing Python files; this command does not enable automatic reload.

## Run → change → observe

In terminal 2:

```bash
curl -i -X POST 'http://127.0.0.1:8000/greetings/Ada' \
  -H 'Content-Type: application/json' \
  -d '{"greeting":"Hello"}'
```

Expect HTTP `200` and `{"message":"Hello, Ada!"}`. Predict what will happen when you add `uppercase=true`, then run:

```bash
curl -i -X POST 'http://127.0.0.1:8000/greetings/Ada?uppercase=true' \
  -H 'Content-Type: application/json' \
  -d '{"greeting":"Hello"}'
```

Expect HTTP `200` and `{"message":"HELLO, ADA!"}`. FastAPI converts the query text into a Python boolean before calling the function.

Now change only the greeting to an empty string:

```bash
curl -i -X POST 'http://127.0.0.1:8000/greetings/Ada?uppercase=true' \
  -H 'Content-Type: application/json' \
  -d '{"greeting":""}'
```

Expect HTTP `422`. The response's `detail` list includes an error at `["body", "greeting"]` with type `string_too_short`. Validation prevents the endpoint from running. Exact error prose may vary across library versions.

## Inspect the contract

Open [interactive documentation](http://127.0.0.1:8000/docs). Expand `POST /greetings/{name}`, select **Try it out**, set `name` to `Ada`, supply `{"greeting":"Hello"}`, and execute. Set `uppercase` to `true` to repeat the experiment. The browser UI normally loads JavaScript/CSS from a CDN and needs internet access; the API itself runs locally.

The machine-readable contract is at [OpenAPI JSON](http://127.0.0.1:8000/openapi.json). The root `/` deliberately has no route and returns `404`.

| Input | Location | Contract |
| --- | --- | --- |
| `name` | Path | Required string, 1–50 characters |
| `uppercase` | Query | Boolean, defaults to `false` |
| `greeting` | JSON body | Required string, 1–40 characters |

These are length constraints, not linguistic validation: whitespace-only strings are accepted, and extra body fields are ignored under Pydantic's default behavior. No authentication or persistence is implemented.

## Verify and stop

In terminal 2, from the project directory:

```bash
.venv/bin/python -m unittest -v
```

The eight tests exercise the HTTP contract in-process using FastAPI's `TestClient`; they do not need Uvicorn running. They cover successful responses, the query option, invalid data, length boundaries, HTTP routing, and generated documentation. With the installed Starlette 1.10.0, TestClient emits an HTTPX deprecation warning suggesting HTTPX2. The tests still pass; no replacement dependency was installed.

Stop the server with **Ctrl+C** in terminal 1. There is no data to reset. See [verification evidence](VERIFICATION.md) for observed results and limitations.

## Files and learning guide

| File | Purpose |
| --- | --- |
| [main.py](main.py) | Complete application and request/response models |
| [test_main.py](test_main.py) | Focused HTTP contract checks |
| [requirements.txt](requirements.txt) | Installed dependency versions |
| [VERIFICATION.md](VERIFICATION.md) | Checks actually performed |
| [MLD definition](MINIMUM_LAB_DEPLOYMENT.md) | Scope and completion criteria |
| [01 — Concepts and fundamentals](mld/01-concepts-and-fundamentals.md) | Framework mental model and boundaries |
| [02 — Tutorial](mld/02-tutorial.md) | General introduction to building APIs with FastAPI |
| [03 — Use cases](mld/03-use-cases.md) | Where FastAPI fits and its trade-offs |
| [04 — Essential links](mld/04-essential-links.md) | Official documentation starting points |
| [05 — GitHub repositories](mld/05-github-repositories.md) | Source and executable examples to inspect |
| [06 — Best practices](mld/06-best-practices.md) | Decisions that make APIs dependable |
| [07 — Bad practices](mld/07-bad-practices.md) | Common mistakes and better alternatives |
| [08 — Next iterations](mld/08-next-iterations.md) | Small optional learning extensions |
