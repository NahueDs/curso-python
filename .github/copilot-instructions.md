# Instructions for AI coding assistants

This repository is a small set of beginner Python exercises and a simple product management CLI (`pre-entrega.py`). The goal of these instructions is to make an AI agent productive immediately when editing, adding small features, or fixing bugs.

Keep guidance concrete and tied to files found in the repo.

## Quick overview

- Language: Python 3 (simple scripts). No packaging or frameworks.
- Entry points: multiple standalone scripts; the main interactive app is `pre-entrega.py`.
- File examples:
  - `pre-entrega.py` — interactive CLI to manage a list of products (in-memory list of dicts). Good reference for input validation and CLI UX patterns used across the repo.
  - `calculador-area.py`, `verificador-edad.py`, `clase1.py`, `clase2.py`... — short single-file examples and exercises.

## What I (the AI) should know before editing

- No tests or CI are present. Keep changes minimal and runnable as standalone scripts.
- Files are intended to be executed directly (python <file>). Avoid introducing complex dependencies or packaging changes.
- `pre-entrega.py` stores data only in memory during runtime (the `productos` list). If adding persistence, document and add a simple file-based approach (JSON) in a new file.

## Coding style and conventions

- Simple, imperative scripts. Use clear, imperative variable names in Spanish (existing files use Spanish prompts and variable names like `productos`, `precio`, `categoria`). Keep UI text in Spanish.
- Input validation is performed inline with loops and `str.isdigit()` checks; follow this pattern when adding similar interactions.
- Keep prints emoji-rich and user-friendly if modifying the CLI (`pre-entrega.py` uses emojis in prompts and warnings).

## Patterns to follow (concrete examples)

- Adding validated numeric input (see `pre-entrega.py`):
  - Use a while True loop, call `.strip()`, check `.isdigit()`, convert to `int`, then break.
  - Example excerpt: `precio = input(...).strip(); if not precio.isdigit(): print(...); else: precio = int(precio); break`.

- Working with categories (unique list extraction): iterate over `productos` and append unique `categoria` values to a `categorias` list (no `set` used in current code). Keep this explicit loop when matching current style.

- When adding new CLI options, follow the main menu pattern in `pre-entrega.py`: show numbered menu, read `opcion`, use `if/elif` branches for each choice, and keep `else` for invalid options.

## Safe edit rules (do not break workflow)

- Never change the user-visible Spanish text to another language.
- Do not add external dependencies (no pip installs) without explicit approval.
- Avoid changing filenames or turning scripts into packages unless instructed.

## Suggested small improvements (safe, low-risk)

When asked to improve code, prefer these low-risk changes:
- Extract repeated input-validation logic into a small helper function in the same file.
- Add a `if __name__ == "__main__":` guard for scripts to make them import-safe.
- Add inline comments in Spanish explaining non-obvious sections.

## Debugging and running locally

- Run scripts directly with the project's Python:
  - In PowerShell (Windows): `python .\pre-entrega.py` or `python .\calculador-area.py`.
- For interactive scripts, manually test input flows; there are no automated tests.

## When to suggest larger changes

If the user asks for persistence across runs, propose adding a small JSON-backed persistence layer and a corresponding migration plan. Document the change in the edited file header and add a short README entry.

## Files to reference in edits

- `pre-entrega.py` — primary interactive app to reference UI conventions and data patterns.
- `verificador-edad.py`, `calculador-area.py`, `clase1.py` — example scripts for style and simplicity.


---

If any section is unclear or you'd like more project-specific examples or a different tone, tell me which files or features to focus on and I'll iterate.