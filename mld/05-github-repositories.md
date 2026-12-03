# Repositories worth inspecting

All three repository URLs were successfully retrieved on **2026-12-01**. These are reference sources, not additional prerequisites. Their examples and test suites were not executed as part of this Lab.

| Repository | Why it matters | What to inspect |
| --- | --- | --- |
| [fastapi/fastapi](https://github.com/fastapi/fastapi) | Official framework source, including the examples used by its documentation. | Start with `docs_src/` examples for body, query, and response models; then compare their expectations with `tests/`. This is the most useful first stop for small examples. |
| [pydantic/pydantic](https://github.com/pydantic/pydantic) | The model validation library used at the API boundary. | Follow README documentation links and inspect model-validation tests when conversion or extra-field behavior is surprising. |
| [Kludex/starlette](https://github.com/Kludex/starlette) | The underlying ASGI framework used by FastAPI. | Inspect routing, response, and TestClient documentation before exploring their implementations. This clarifies which capabilities belong to the underlying web layer. |

Begin with executable examples rather than reading framework internals from top to bottom. Compare the version you are running with the repository tag before assuming behavior on the default branch is identical. Large application templates are intentionally omitted: the immediate goal is to understand one API boundary without unrelated infrastructure.
