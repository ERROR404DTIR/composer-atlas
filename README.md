<div align="center">

<img src="assets/flow.svg" alt="composer-atlas workflow" width="100%">

# composer-atlas

**Audit Composer lockfiles locally for dependency inventory, license coverage, version drift and missing package metadata.**

![License](https://img.shields.io/badge/license-MIT-8b9cfb) ![Runtime](https://img.shields.io/badge/runtime-Python%203.10+-55d6be) ![Dependencies](https://img.shields.io/badge/dependencies-none-8ed081)

</div>

## Why it exists

Audit Composer lockfiles locally for dependency inventory, license coverage, version drift and missing package metadata. No package installation is required. The tool keeps the source file under your control and produces a result you can inspect before using elsewhere.

## Features

- Inventories production and development packages
- Reports missing license and distribution metadata
- Compares two lockfiles for added, removed and version-changed packages

## Quick start

Python 3.10+ · Python standard library only.

~~~bash
python3 main.py composer.lock --json
~~~

No package installation is required.

## Verify

~~~bash
python3 -m unittest discover -s tests -v
~~~

The test suite uses synthetic fixtures and temporary files. It does not need production credentials, external APIs or private data.

## Data handling and limitations

- Processing is local; no telemetry or remote upload is built in.
- The checks are deliberately conservative and are not a substitute for the target runtime's official validator.
- Review generated reports before making operational changes.

## Project layout

- `main.py` — application entry point and core logic.
- `tests/` — automated regression checks.
- `assets/flow.svg` — animated workflow illustration.
- `LICENSE` — MIT License.

## Contributing

Bug reports should include a small synthetic example and the exact command used. Keep changes focused, add a regression test, and run the test command above before opening a pull request.

## License

MIT. See [LICENSE](LICENSE).
