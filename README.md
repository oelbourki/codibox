# codibox

[![PyPI](https://img.shields.io/pypi/v/codibox)](https://pypi.org/project/codibox/)
[![CI](https://github.com/oelbourki/codibox/actions/workflows/ci.yml/badge.svg)](https://github.com/oelbourki/codibox/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Run Python code written by an LLM in a Docker sandbox, and get the charts, CSV files and output back.**

Agents that analyse data need to run the code they write. Running it directly on your machine gives that code your files and your network. codibox runs it in a container with no network access and no Linux capabilities, then returns the results as a Python object.

<p align="center">
  <img src="https://raw.githubusercontent.com/oelbourki/codibox/main/assets/msedge_t8P7Uoe4tf.png" alt="Example dashboard: the generated code" width="48%" />
  <img src="https://raw.githubusercontent.com/oelbourki/codibox/main/assets/msedge_ZhiiatsgMj.png" alt="Example dashboard: the resulting chart" width="48%" />
</p>

## Quick start

You need Python 3.10+ and a running Docker.

```bash
pip install codibox
```

```python
from codibox import CodeExecutor

# The first run builds the image and starts the container
executor = CodeExecutor(backend="docker", auto_setup=True)

result = executor.execute(
    code="""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv")
df.groupby("region")["amount"].sum().plot.bar()
plt.savefig("temp_code_files/sales.png")
""",
    input_files=["sales.csv"],
)

print(result.success)    # True
print(result.images)     # ['/tmp/temp_code_files/sales.png']
print(result.stderr)     # the traceback, if the code failed
```

Save charts in `temp_code_files/`. Input files are placed next to the code, so it can open them by name.

## How the sandbox is restricted

| Restriction | Setting |
|---|---|
| No network | `--network none` |
| No Linux capabilities | `--cap-drop all` |
| Limited number of processes | `--pids-limit 124` |
| Temporary files kept in memory, 124 MB at most | `--tmpfs /tmp:rw,size=124M` |
| Runs as a normal user, not root | `USER sandboxuser` in the [Dockerfile](docker/Dockerfile) |
| Stops waiting for slow code | `timeout` option, 300 seconds by default |

**Limits to know about.** A container shares the kernel of its host, so this is not as strong as a virtual machine. One container serves every run: the working folder is deleted after each run, but the container itself is not reset. There is no memory limit by default.

## Two backends

| | `docker` (default) | `host` |
|---|---|---|
| Isolation | Yes | **None: the code runs with your permissions** |
| Network | No | Yes |
| Use it for | Code you did not write | Your own code, or places without Docker |

`CodeExecutor(backend="host")` has the same interface.

## Set up the container yourself

```bash
git clone https://github.com/oelbourki/codibox.git
cd codibox
./examples/setup_example.sh
```

The script builds the image from `docker/` and starts a container named `sandbox`. Packages must be installed in the image, because the container has no network. To add one, edit `docker/requirements.txt` and build again.

## Examples

- [`examples/basic_usage.py`](examples/basic_usage.py): run code and read the results
- [`examples/ai_analyst`](examples/ai_analyst): a Streamlit dashboard that creates charts
- [AgenticDataAnalyst](https://github.com/oelbourki/AgenticDataAnalyst): a LangGraph agent that uses codibox to answer questions about CSV files

The full API is in [docs/REFERENCE.md](docs/REFERENCE.md).

## Development

```bash
pip install -e ".[dev]"
./examples/setup_example.sh
pytest
```

Without a container, the Docker tests are skipped. See [CONTRIBUTING.md](CONTRIBUTING.md) for the release steps.

## License

MIT. Made by [Otmane El Bourki](https://oelbourki.com).
