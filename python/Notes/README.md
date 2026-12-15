# Python for DevOps and Cloud — Learning Roadmap

This is a practical study guide, not a list of tools to install all at once.
The goal is to write small, reliable automation that is safe to operate and
easy for another engineer to review.

> **2027 note:** This roadmap was written in December 2026. Runtime and SDK
> support changes; choose a stable, supported CPython version for the target
> environment and verify current vendor compatibility before starting a
> production project.

## What Python is for in these roles

Python is useful for command-line tools, API integrations, cloud inventory,
configuration validation, operational reports, test automation, and
event-driven functions. It complements Bash, cloud CLIs, and infrastructure
as code; it does not need to replace them.

Use the simplest suitable tool:

- Use shell commands for short, clear pipelines.
- Use Python when you need structured data, branching, reusable logic,
  richer error handling, API calls, or tests.
- Use an infrastructure-as-code tool to describe and manage infrastructure
  state. Use Python for supporting automation and integrations.

## Learning order

### 1. Core Python — essential

Learn these before cloud SDKs:

- Values and types: strings, integers, floats, booleans, `None`.
- Collections: lists, tuples, dictionaries, and sets.
- Conditions, loops, functions, imports, and modules.
- Exceptions and input validation.
- Reading and writing text, JSON, and CSV files.
- Basic classes only when they make a design clearer.
- Type hints for function inputs, return values, and structured data.

The current assignment is good practice for input, conditionals, dictionaries,
and file handling. Make sure you can explain each line before moving to cloud
automation.

### 2. Useful standard library for automation — essential

| Module | Common use |
|---|---|
| `argparse` | Build command-line options and help text |
| `pathlib` | Work with filesystem paths |
| `json`, `csv` | Read and write common data formats |
| `os`, `sys` | Environment variables and process information |
| `subprocess` | Call an external command when a library is not appropriate |
| `logging` | Emit diagnostic messages with levels |
| `datetime` | Work with timestamps and time zones |
| `tempfile`, `shutil` | Temporary files and safe file operations |
| `unittest` | Test code using Python's standard library |

Prefer `pathlib` over manually joining path strings. Prefer `subprocess.run()`
with an argument list, an explicit timeout, and checked exit status. Avoid
building shell commands from user input.

```python
import subprocess

result = subprocess.run(
    ["git", "status", "--short"],
    check=True,
    capture_output=True,
    text=True,
    timeout=30,
)
print(result.stdout)
```

### 3. Reliable command-line automation — essential

For scripts that other people or CI jobs will run, learn to:

- Accept options and validate them instead of editing constants in the code.
- Return a useful exit code: zero for success, non-zero for failure.
- Log what the tool is doing without printing credentials or sensitive data.
- Handle expected errors explicitly; do not silently ignore failures.
- Support a preview or `--dry-run` mode before making changes.
- Make repeated runs safe where possible (idempotency).
- Set timeouts; paginate API results; respect service rate limits.
- Retry only appropriate failures, using bounded backoff, and avoid blindly
  retrying operations that might create duplicate resources.

### 4. Python project quality — essential for team work

Learn a small, consistent toolchain:

- Use a virtual environment so project packages do not pollute system Python.
- Declare project configuration and dependencies in `pyproject.toml`.
- Pin or lock dependencies according to the team's deployment process.
- Use a formatter/linter such as Ruff.
- Write automated tests; `pytest` is widely used, while `unittest` is built in.
- Add type checking with mypy or Pyright as project size and team standards
  require.
- Run tests and checks in CI before packaging or deployment.

Do not install every tool globally or add dependencies without a reason.
Choose the environment and dependency workflow used by your team.

### 5. HTTP APIs and data formats — essential

Cloud automation often communicates over APIs. Understand:

- HTTP methods, status codes, headers, JSON, and TLS.
- Authentication and authorization are different concerns.
- Request timeouts, pagination, rate limits, and transient errors.
- Schema/input validation and clear reporting of API errors.
- How to avoid logging access tokens, passwords, or personal data.

Start with a small read-only API call. Add retries only after understanding
which errors are transient and whether repeating the request is safe.

### 6. One cloud provider SDK — job-dependent

Learn the provider used by your target role first; do not try to master every
cloud at once.

| Provider | Python entry point | Identity approach to learn |
|---|---|---|
| AWS | Boto3 service clients/resources | IAM roles and temporary credentials |
| Azure | Azure SDK libraries, including `azure-identity` | Managed identity and Microsoft Entra authentication |
| Google Cloud | Service-specific `google-cloud-*` client libraries | Application Default Credentials and workload identity |

Practice read-only tasks first: list resources, filter by tags/labels, and
produce a report. Learn the difference between resource-management APIs and
data/service client APIs. Do not put long-lived cloud keys in source files or
commit them to Git.

### 7. Security and operational reliability — essential

- Apply least privilege: give automation only the actions and resources it
  needs.
- Prefer short-lived credentials and workload/instance identity over static
  keys.
- Read secrets from an approved secret manager or injected environment; never
  hard-code or commit them.
- Validate external input, quote paths, and avoid unsafe shell interpolation.
- Use TLS certificate verification; do not disable it to “fix” a connection.
- Make destructive actions explicit, reviewable, and guarded by a dry run or
  approval where appropriate.
- Keep logs useful but redact secrets and sensitive values.
- Test failure cases, not only the successful path.

### 8. Observability — useful for production automation

Use structured application logs and meaningful error messages first. For
services and long-running automation, learn metrics and distributed tracing
with OpenTelemetry and the observability platform used by the employer.
Check the current maturity and support status of the specific telemetry
signals and exporters you plan to use.

### 9. Optional specializations

Choose these based on the job, not as prerequisites for learning Python:

- Async I/O (`asyncio`) for workloads that benefit from concurrent network
  operations; verify that the chosen SDK supports the required async API.
- AWS Lambda, Azure Functions, or Google Cloud Functions for event-driven
  automation.
- Python integrations with Ansible, CI/CD systems, or infrastructure-as-code
  workflows.
- Containers and Kubernetes client libraries when the role requires them.
- Web frameworks such as FastAPI when you need to build an API service.

## A practical progression

1. Finish small console exercises using input, conditions, dictionaries, and
   files.
2. Turn one exercise into a CLI with arguments, validation, and clear exit
   behavior.
3. Add logging and tests, including invalid input and file errors.
4. Read a public API and save selected results as JSON or CSV.
5. Choose one cloud SDK and build a read-only inventory/report tool using
   temporary identity-based credentials.
6. Add pagination, timeouts, retries for safe transient failures, and a dry
   run before attempting any cloud changes.
7. Package the tool, run checks in CI, document setup, and test it in a
   non-production account.

## Job-ready checklist

- [ ] I can write functions, loops, conditionals, and dictionaries without
  copying a template.
- [ ] I can read/write JSON and CSV and handle missing or invalid data.
- [ ] I can build a CLI, validate arguments, and return useful exit codes.
- [ ] I can use a virtual environment and explain where dependencies come from.
- [ ] I can write and run tests, including failure cases.
- [ ] I can call an API safely with authentication, timeouts, and pagination.
- [ ] I can use one cloud provider SDK with role/workload-based credentials.
- [ ] I can add logging without leaking secrets.
- [ ] I can make automation reviewable, repeatable, and safe to rerun.
- [ ] I can explain when Python is the right tool versus Bash, a cloud CLI, or
  infrastructure as code.

## Official references

- [Python version status](https://devguide.python.org/versions/)
- [Python virtual environments](https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/)
- [Python project metadata with `pyproject.toml`](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/)
- [Python `subprocess` documentation](https://docs.python.org/3/library/subprocess.html)
- [AWS SDK for Python (Boto3) quickstart](https://docs.aws.amazon.com/boto3/latest/guide/quickstart.html)
- [Azure SDK for Python overview](https://learn.microsoft.com/en-us/azure/developer/python/sdk/azure-sdk-overview)
- [Google Cloud Python client libraries](https://cloud.google.com/python/docs/reference)
- [pytest documentation](https://docs.pytest.org/en/stable/)
- [Ruff documentation](https://docs.astral.sh/ruff/)
- [OpenTelemetry Python documentation](https://opentelemetry.io/docs/languages/python/)
