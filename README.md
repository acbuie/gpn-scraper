# gpn-scraper

A small CLI tool for scraping feature geometries from the Gazetteer of Planetary
Nomenclature.

## Installation

The tool is not yet available on PyPI.

<!-- ```sh -->
<!-- # uv -->
<!-- uv tool install gpn-scraper -->
<!---->
<!-- # or, uvx to install and run once -->
<!-- uvx --from gpn-scraper gpn -->
<!---->
<!-- # pipx -->
<!-- pipx install gpn-scraper -->
<!-- ``` -->

Instead, use `uv` or `pipx` to install the tool from GitHub.

```sh
# uv
uv tool install git+https://github.com/acbuie/gpn-scraper

# or, uvx to install and run once
uvx --from git+https://github.com/acbuie/gpn-scraper gpn

# pipx
pipx install https://github.com/acbuie/gpn-scraper
```

Or, via GitHub:
Clone the repository locally, then run `uv sync` to sync the dependencies.

---

The `gpn-scraper` package exposes the `gpn` command.

If installed with `uv` or `pipx`, the application is available on the PATH.

```sh
gpn ...
```

Otherwise, if built from source, use `uv` to run locally.

```sh
uv run gpn ...
```

## Usage

### Quick Start

The `gpn` tool contains a few functions.
The main function, `scrape`, is used to fetch target and feature information
with 2 required arguments: `target` and `features`.

Supply a `target` and a list of `features`:

```sh
# single feature
gpn scrape moon crater

# more verbose
gpn scrape --target moon --features crater
gpn scrape -t moon -f crater

# list of features
gpn scrape moon -f crater mons

# features with spaces
gpn scrape moon -f crater mons 'astronaut-named features'
```

Thanks to `cyclopts`, `gpn` will offer helpful suggestions for misspellings and
provides a list of valid features.

```sh
gpn scrape moon -f montes
# Invalid value "montes" for -f. Choose from: ... Did you mean "mons"?
```

Invalid features for a target will be marked as such but will not impact valid requests:

```sh
gpn scrape mars -f chaos sinus
# Warning: ['sinus'] is not a valid feature on mars, ignorning.

gpn scrape moon -f chaos flumen
# Warning: ['chaos', 'flumen'] are not valid features on moon, ignorning.
```

Not all targets contain overlapping feature types.
Use `list-features` to see a list of valid features for a target.

```sh
gpn list-features moon
# Moon features
# albedo feature      astronaut-named features   catena         crater   dorsum
# fossa               lacus                      mare           mons     oceanus
# palus               planitia                   promontorium   rima     rupes
# satellite feature   sinus                      statio         vallis
```

### Utility

Check version or help text:

```sh
gpn --version
gpn --help
```
