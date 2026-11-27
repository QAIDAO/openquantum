# OpenQuantum

This repository was initialized from the [OpenQuantum 0.0.4 source distribution](https://pypi.org/project/openquantum/0.0.4/).
That distribution contains the project description, license, and packaging metadata.
The Python implementation is still needed to build a usable package.

## Development

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and run these commands from the repository root.
The repository uses Python 3.12 for local development and CI.

```sh
uv python install
uv sync --locked
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked python -m pytest
```

Use `uv run --locked ruff format .` to format changes. Use `uv add --dev` for development tools and `uv add` for confirmed runtime dependencies, then commit both `pyproject.toml` and `uv.lock`. Open a pull request to run the same checks and build the sdist and wheel on GitHub.

Place the implementation under `src/` when it is recovered, confirm its imports, and declare their distribution names as runtime dependencies. The historical requirements are in the [0.0.4 metadata](https://pypi.org/pypi/openquantum/0.0.4/json). They include `pytorch>=2.0.0`, which needs to be reconciled with the implementation. Remove `tool.uv.package = false` at that point to enable editable installs.

## Release

```sh
uv build --no-sources
uv run --locked twine check --strict dist/*.whl dist/*.tar.gz
```

After the implementation is restored and PyPI Trusted Publishing is configured, set an unused version in `pyproject.toml`, update `uv.lock` with `uv lock`, and publish a GitHub Release from that commit with its matching tag, such as `v0.0.5`. The release workflow checks for Python modules, validates the tag, and installs the wheel in a clean environment before uploading to PyPI.

## Updata 2026.01.22.
/x-poem: Projection-Operator embEdding froM eXcited wavefunctions neural-nets/

Representing molecular excited-state wavefunctions on quantum computers through these schemes requires more qubits than the number of electrons contained in the molecule, as these qubits are used to describe the spin-orbital information of the electrons. This largely limits the direct application of commercial quantum computers to molecular and material design. The cost of building quantum computers increases sharply with the number of qubits, which is a direct challenge for future quantum computing applications.  

We can assert that the information obtained from simulating electronic systems according to the Schrödinger equation and first principles on classical computers is a subset of what quantum computers can achieve for the same task. This makes it highly attractive to develop a class of algorithms that integrate cost-controllable quantum computing into material design.  

First, we used PySCF to obtain the ground-state wavefunctions of molecular candidates. Second, to obtain the excited-state wavefunctions of the molecules, we constructed a Slater-Ansatz and solved it in the form of a neural network wavefunction combined with Monte Carlo sampling. Further, under the action of selected projection operators, the computed excited-state wavefunctions yielded a low-dimensional effective Hamiltonian. When we chose the chemical basis sets "3-21g" and "6-31g**", we obtained the density matrices of input quantum states, respectively. 

