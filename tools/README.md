# Tools

Store deterministic Python scripts here for repeatable execution.

Tools should:

- Read credentials from `.env`
- Accept explicit inputs through CLI args, environment variables, or documented config
- Write disposable intermediates to `.tmp/`
- Print clear errors and exit non-zero when they fail

Before adding a new script, check whether an existing project script can be reused or moved here without breaking imports.
