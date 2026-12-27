# Codibox Examples

This directory contains example applications demonstrating how to use the `codibox` package.

## Examples

### 1. `basic_usage.py` - Simple Code Execution

Basic examples showing how to use `DockerCodeExecutor` to execute Python code and extract results.

**Run:**
```bash
python basic_usage.py
```

**What it demonstrates:**
- Executing simple Python code
- Generating charts with matplotlib
- Extracting images and CSV files
- Error handling

### 2. `ai_analyst/streamlit_chart_generator.py` - Complete Streamlit App

A full-featured Streamlit dashboard for generating charts from data using codibox.

**Run:**
```bash
cd ai_analyst
streamlit run streamlit_chart_generator.py
```

**What it demonstrates:**
- Complete Streamlit application
- Interactive chart generation
- Dataset selection and preview
- Code examples and templates
- Image display and processing

**Requirements:**
- Docker container named "sandbox" must be running
- Sample datasets in `examples/datasets/` directory (optional)
- Install: `pip install streamlit pandas codibox`

## Setup

### 1. Install Dependencies

```bash
pip install streamlit pandas codibox
```

### 2. Setup Docker Container

```bash
# Run from the repository root. Packages go into the image: the container has no network.
docker build -t python_sandbox:latest docker/
docker run -d --name sandbox --network none --cap-drop all \
  --pids-limit 124 --tmpfs /tmp:rw,size=124M \
  python_sandbox:latest sleep infinity
```

### 3. Add Sample Datasets (Optional)

Create a `datasets/` folder in this directory and add CSV files:

```bash
mkdir -p examples/datasets
# Add your CSV files here
```

Optionally create `datasets/metadata.json`:

```json
[
  {
    "filename": "data.csv",
    "description": "Sample dataset description"
  }
]
```

## Usage

### Basic Usage Example

```python
from codibox import DockerCodeExecutor

executor = DockerCodeExecutor(container_name="sandbox")

result = executor.execute(
    code="""
    import matplotlib.pyplot as plt
    plt.plot([1, 2, 3, 4, 5])
    plt.savefig('temp_code_files/chart.png')
    plt.show()
    """
)

if result.success:
    print(f"Generated {len(result.images)} images")
    for img in result.images:
        print(f"  - {img}")
```

### Streamlit App

The Streamlit app provides a complete UI for:
- Selecting datasets
- Writing Python code
- Generating charts
- Viewing results

## Docker Container Setup

The examples require a Docker container named "sandbox". Here's how to set it up:

### Quick Setup

```bash
# Run from the repository root. Packages go into the image: the container has no network.
docker build -t python_sandbox:latest docker/
docker run -d --name sandbox --network none --cap-drop all \
  --pids-limit 124 --tmpfs /tmp:rw,size=124M \
  python_sandbox:latest sleep infinity
```

### Verify Container

```bash
# Check if container is running
docker ps | grep sandbox

# If not running, start it
docker start sandbox
```

## Troubleshooting

### Container Not Found

```bash
# Check if container exists
docker ps -a | grep sandbox

# If exists but stopped, start it
docker start sandbox

# If doesn't exist, create it (see Setup above)
```

### Import Errors

```bash
# Make sure codibox is installed
pip install -e ../codibox

# Or add to path
export PYTHONPATH="${PYTHONPATH}:$(pwd)/.."
```

### No Images Generated

Make sure your code:
1. Saves images to `temp_code_files/` directory
2. Uses `plt.savefig('temp_code_files/chart.png')`
3. Calls `plt.show()` or `plt.close()`

## Next Steps

- Read the [main README](../README.md) for full documentation
- Check [USAGE_EXAMPLES.md](../USAGE_EXAMPLES.md) for more examples
- See [QUICK_START.md](../QUICK_START.md) for quick setup guide
