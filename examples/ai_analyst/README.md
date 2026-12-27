# AI Analyst - Streamlit Chart Generator

A complete Streamlit application demonstrating codibox for generating charts from data.

## Overview

This example shows how to build an interactive data analysis dashboard using codibox. Users can:
- Select datasets
- Write Python code to generate charts
- View generated visualizations
- Preview data and statistics

## Features

- 📁 **Dataset Browser**: Browse and select CSV files
- 📝 **Code Editor**: Write Python code with syntax highlighting
- 📊 **Chart Generation**: Execute code safely in Docker
- 🖼️ **Image Display**: View generated charts inline
- 📄 **Output Viewer**: See execution results and errors
- 💡 **Code Examples**: Pre-built templates for common visualizations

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

Or use the setup script from the parent directory:

```bash
cd ..
./setup_example.sh
```

### 3. Add Sample Datasets (Optional)

Create a `datasets/` folder and add CSV files:

```bash
mkdir -p datasets
cp your_data.csv datasets/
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

### Run the Application

```bash
streamlit run streamlit_chart_generator.py
```

The app will open in your browser at `http://localhost:8501`

### Generate Charts

1. **Select a dataset** from the sidebar
2. **Write Python code** in the code editor (or use examples)
3. **Click "Execute Code & Generate Chart"**
4. **View results** - charts will appear automatically

### Code Requirements

Your code should:
- Load data: `df = pd.read_csv('filename.csv')`
- Create visualizations: `plt.plot()`, `sns.scatterplot()`, etc.
- Save charts: `plt.savefig('temp_code_files/chart.png')`
- Show plots: `plt.show()`

## Example Code

### Simple Histogram

```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")
plt.figure(figsize=(10, 6))
df["column_name"].hist(bins=20)
plt.title("Distribution")
plt.savefig("temp_code_files/chart.png")
plt.show()
```

### Scatter Plot

```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")
plt.figure(figsize=(10, 6))
plt.scatter(df["x"], df["y"])
plt.savefig("temp_code_files/chart.png")
plt.show()
```

## File Structure

```
ai_analyst/
├── streamlit_chart_generator.py  # Main application
├── README.md                      # This file
└── datasets/                      # Optional: sample datasets
    ├── *.csv
    └── metadata.json
```

## Troubleshooting

### Container Not Running

```bash
# Check status
docker ps | grep sandbox

# Start if stopped
docker start sandbox
```

### No Images Generated

Make sure your code:
1. Saves to `temp_code_files/` directory
2. Uses `plt.savefig('temp_code_files/chart.png')`
3. Calls `plt.show()` or `plt.close()`

### Import Errors

```bash
# Install codibox
pip install -e ../../codibox

# Or add to path
export PYTHONPATH="${PYTHONPATH}:$(pwd)/../.."
```

## Next Steps

- Read the [main codibox README](../../README.md) for full documentation
- Check [other examples](../README.md) for more patterns
- See [USAGE_EXAMPLES.md](../../USAGE_EXAMPLES.md) for advanced usage
