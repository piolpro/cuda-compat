# cuda-compat

Check NVIDIA driver, CUDA runtime, PyTorch and llama.cpp compatibility before installing local AI stacks.

![CI](https://github.com/piolpro/cuda-compat/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

`cuda-compat` turns scattered driver/runtime/framework version facts into explicit compatibility findings. It is conservative: unknown versions produce warnings instead of false confidence.

## Features

- Parses CUDA, driver and PyTorch version strings
- Compares runtime/driver major compatibility
- Flags CPU-only PyTorch builds on NVIDIA machines
- Produces remediation-oriented JSON findings
- Useful in setup scripts and support reports

## Install

```bash
pip install .
```

For development, clone the repository and run it directly:

```bash
python -m pip install -e .
```

## Quick start

```bash
cuda-compat check --driver 560.35 --cuda 12.4 --torch-version 2.5.1 --torch-cuda cu124
cuda-compat check --json report.json
cuda-compat check --torch-version 2.5.1 --torch-cuda cpu
```

## Test

```bash
python -m unittest discover -s tests -v
```

The core library uses only the Python standard library unless explicitly documented otherwise.

## License

MIT. See [LICENSE](LICENSE).
