# PEP 695 Typing, PEP 750 `t`-Strings & `uv` Toolchain Standards

## 1. Modern Type System Idioms (Python 3.12–3.14+)

- **PEP 695 Type Parameters**: Eliminate `TypeVar` / `Generic` boilerplate:
  ```python
  type JsonScalar = str | int | float | bool | None
  type JsonValue = JsonScalar | list[JsonValue] | dict[str, JsonValue]

  def chunked[T](items: list[T], size: int) -> list[list[T]]:
      if size <= 0:
          raise ValueError("size must be positive")
      return [items[i : i + size] for i in range(0, len(items), size)]
  ```
- **PEP 649 / 749 Deferred Annotations**: In Python 3.14+, annotations evaluate lazily via `__annotate__`, cutting import-time overhead and removing most stringified forward-reference hacks (`"MyClass"`).
- **Structural Protocols Over Inheritance**: Define small `typing.Protocol` interfaces at the consumer boundary so domain logic stays decoupled from concrete HTTP/DB drivers.
- **`Self` & `override` (PEP 673 / PEP 698)**: Annotate fluent builders with `typing.Self` and subclass methods with `@typing.override` so refactors fail statically if a base method signature changes.

## 2. PEP 750 Template Strings (`t`-Strings) for Safe DSLs

In Python 3.14+, `t"..."` produces a `string.templatelib.Template` rather than eagerly concatenating a `str`, separating static template fragments from interpolated values (`Interpolation` objects):
- Use `t`-strings when authoring SQL builders, HTML sanitizers, or shell-safe command formatters so untrusted user values are parameterized or escaped structurally rather than interpolated raw.
- Never allow raw `f"SELECT ... {user_input}"` queries—treat `f`-strings in SQL/shell sinks as P0 security defects.

## 3. `uv` Project & CI Discipline

- **Reproducible Lockfiles**:
  ```bash
  uv init --package my-service
  uv python pin 3.13          # or 3.14t for free-threaded targets
  uv add httpx pydantic
  uv add --dev ruff mypy pytest pytest-asyncio
  uv sync --locked            # CI invariant: fail if pyproject.toml and uv.lock drift
  ```
- **Single-File Ephemeral Scripts (PEP 723)**: Embed inline metadata (`# /// script`) and execute via `uv run script.py` so ops utilities never pollute global site-packages.
- **Static & Test Gates**:
  ```bash
  uv run ruff check --select E,F,I,UP,B,ASYNC,S src/ tests/
  uv run ruff format --check src/ tests/
  uv run mypy src/ --strict
  uv run pytest tests/ --cov=src --cov-report=term-missing
  ```
