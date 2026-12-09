# dooms-cli

> A dramatic countdown for the end of everything -- or at least the end of your current terminal session.

`dooms-cli` is a Python command-line experience with a full-screen countdown, a large `DOOM` banner, a subtle green smoke field, and original villainous quotes.

<!-- TODO: Add a short demo GIF here once one is recorded. -->

## Features

- Full-screen live countdown rendered with [Rich](https://github.com/Textualize/rich).
- `DOOM` banner generated with the `slant` font from [pyfiglet](https://github.com/pwaller/pyfiglet).
- Lightweight green smoke particles that adapt to the terminal dimensions.
- Original one-line quotes that rotate every six seconds.
- Local-time target override with clear validation errors.
- Graceful exit message when `Ctrl+C` is pressed.

## Requirements

- Python 3.9 or newer.
- A terminal at least 60 columns wide and 20 rows high.

## Installation

Install the published package with pip:

```console
pip install dooms-cli
```

To install the local project in editable mode:

```console
python -m pip install -e .
```

## Usage

Start the countdown:

```console
dooms
```

The same application can also be launched as a Python module:

```console
python -m dooms
```

Press `Ctrl+C` to leave the live view. The program exits successfully with:

```text
Doom averted. For now.
```

## Options

```console
dooms --help
dooms --version
dooms --target 2026-12-18
dooms --target 2026-12-18T00:00
```

| Option | Description |
| --- | --- |
| `--target YYYY-MM-DD` | Count down to midnight on a local calendar date. |
| `--target YYYY-MM-DDTHH:MM` | Count down to a local date and time. |
| `--version` | Print the installed version. |
| `--help` | Show command-line help. |

The built-in target is `2026-12-18 00:00` in the local timezone. Target dates are configuration, not prophecy: verify the date and time against official sources before relying on the countdown.

## Development

Create and activate a virtual environment, then install the project and development tools:

```console
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e .
python -m pip install pytest build
```

Run the tests:

```console
python -m pytest
```

Build the source distribution and wheel:

```console
python -m build
```

The tests cover countdown boundaries and smoke-particle updates without requiring a real terminal.

## Project layout

```text
dooms-cli/
|-- dooms/
|   |-- banner.py       # DOOM banner generation
|   |-- cli.py          # Argument parsing and live terminal view
|   |-- config.py       # Target, quotes, colors, and display settings
|   |-- countdown.py    # Pure countdown calculations
|   `-- smoke.py        # Pure particle updates and smoke rendering
|-- tests/
|   |-- test_countdown.py
|   `-- test_smoke.py
|-- LICENSE
|-- README.md
`-- pyproject.toml
```

## License

Released under the MIT License. See [LICENSE](LICENSE).
