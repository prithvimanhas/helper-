# Argos Translate CLI

A minimal command-line translator built on [Argos Translate](https://www.argosopentech.com/), an offline neural MT engine.

## Setup

```bash
pip install -r requirements.txt
```

Then install at least the English package and one target language package:

```python
import argostranslate.package

argostranslate.package.update_package_index()
available = argostranslate.package.get_available_packages()

for code in ("en", "de"):  # add any codes you need
    pkg = next(p for p in available if p.from_code == "en" and p.to_code == code) \
        if code != "en" else next(p for p in available if p.code == "en")
    argostranslate.package.install_from_path(pkg.download())
```

(Run this once — packages are installed locally and don't need to be re-downloaded.)

## Usage

Interactive:

```bash
python translate_cli.py
```

Non-interactive:

```bash
python translate_cli.py --target de --text "Hello, world"
```

The tool lists whatever English -> X packages you currently have installed —
add a new language package and it shows up automatically, no code changes needed.
