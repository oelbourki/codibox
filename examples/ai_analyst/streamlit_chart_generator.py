"""
Streamlit Chart Generator Example - AI Analyst

A complete example application using codibox to generate charts from data.

This example demonstrates:
- Using codibox.DockerCodeExecutor to execute Python code
- Generating charts with matplotlib/seaborn
- Displaying results in Streamlit
- Handling input data files

Requirements:
- Docker container named "sandbox" must be running
- Sample datasets in ./datasets/ directory
- Install: pip install streamlit pandas codibox
"""

import streamlit as st
import json
import subprocess
from pathlib import Path
import pandas as pd
import sys

# Add codibox to path (go up two levels from examples/ai_analyst/)
codibox_path = Path(__file__).parent.parent.parent
if str(codibox_path) not in sys.path:
    sys.path.insert(0, str(codibox_path.parent))

from codibox import DockerCodeExecutor, ImageProcessor

# Page config
st.set_page_config(
    page_title="Codibox Chart Generator",
    page_icon="📊",
    layout="wide"
)

def check_docker_container():
    """Check if Docker container is running."""
    try:
        result = subprocess.run(
            ["docker", "ps", "--filter", "name=sandbox", "--format", "{{.Names}}"],
            capture_output=True,
            text=True,
            timeout=5
        )
        return "sandbox" in result.stdout
    except:
        return False

def load_datasets_info():
    """Get information about available datasets."""
    datasets = []
    current_dir = Path(__file__).parent
    
    # First, check for CSV files in the current directory (ai_analyst)
    for csv_file in current_dir.glob("*.csv"):
        try:
            df = pd.read_csv(csv_file)
            datasets.append({
                "name": csv_file.name,
                "rows": len(df),
                "columns": len(df.columns),
                "column_names": list(df.columns),
                "file_path": str(csv_file)
            })
        except Exception as e:
            st.warning(f"Error loading {csv_file.name}: {e}")
    
    # Then, look for datasets in the datasets subdirectory
    datasets_dir = current_dir / "datasets"
    if not datasets_dir.exists():
        datasets_dir = current_dir.parent / "datasets"
    
    if datasets_dir.exists():
        for csv_file in datasets_dir.glob("*.csv"):
            # Skip if already added from current directory
            if csv_file.name not in [d["name"] for d in datasets]:
                try:
                    df = pd.read_csv(csv_file)
                    datasets.append({
                        "name": csv_file.name,
                        "rows": len(df),
                        "columns": len(df.columns),
                        "column_names": list(df.columns),
                        "file_path": str(csv_file)
                    })
                except Exception as e:
                    st.warning(f"Error loading {csv_file.name}: {e}")
    
    return datasets

def load_metadata():
    """Load dataset metadata."""
    # Look for metadata in the ai_analyst directory or parent examples directory
    metadata_path = Path(__file__).parent / "datasets" / "metadata.json"
    if not metadata_path.exists():
        metadata_path = Path(__file__).parent.parent / "datasets" / "metadata.json"
    
    if metadata_path.exists():
        with open(metadata_path, 'r') as f:
            return json.load(f)
    return []

# Check Docker container
if not check_docker_container():
    st.error("⚠️ Docker container 'sandbox' is not running!")
    st.info("""
    **To fix this:**
    
    1. Setup Docker container:
       ```bash
       docker run -d --name sandbox --network none --cap-drop all \\
         --pids-limit 124 --tmpfs /tmp:rw,size=124M \\
         python:3.10-slim sleep infinity
       ```
    
    2. Install required packages in container:
       ```bash
       docker exec sandbox pip install pandas matplotlib seaborn jupyter nbconvert ipynb-py-convert
       ```
    
    3. Or check if container exists:
       ```bash
       docker ps -a | grep sandbox
       docker start sandbox
       ```
    """)
    st.stop()

# Initialize codibox executor
executor = DockerCodeExecutor(container_name="sandbox")
processor = ImageProcessor()

def main():
    st.title("📊 Codibox Chart Generator")
    st.markdown("Generate charts from data using **codibox** - safe code execution in Docker")
    
    # Sidebar
    with st.sidebar:
        st.header("📁 Available Datasets")
        
        datasets = load_datasets_info()
        metadata = load_metadata()
        
        if not datasets:
            st.warning("No datasets found!")
            st.info("""
            **To add datasets:**
            
            1. Add CSV files directly to this directory (e.g., `customer_data.csv`)
            2. Or create a `datasets/` folder and add CSV files there
            3. Optionally create `datasets/metadata.json` with descriptions
            """)
            return
        
        # Dataset selector
        dataset_names = [d["name"] for d in datasets]
        selected_dataset = st.selectbox(
            "Select Dataset",
            dataset_names,
            help="Choose a dataset to work with"
        )
        
        # Show dataset info
        selected_info = next(d for d in datasets if d["name"] == selected_dataset)
        st.subheader("Dataset Info")
        st.write(f"**Rows:** {selected_info['rows']:,}")
        st.write(f"**Columns:** {selected_info['columns']}")
        st.write("**Columns:**")
        for col in selected_info['column_names']:
            st.write(f"  - {col}")
        
        # Show metadata description if available
        dataset_meta = next((m for m in metadata if m.get("filename") == selected_dataset), None)
        if dataset_meta:
            st.subheader("Description")
            st.info(dataset_meta.get("description", "No description available"))
    
    # Main content area
    tab1, tab2, tab3 = st.tabs(["🎯 Generate Chart", "📝 Code Examples", "📊 Dataset Preview"])
    
    with tab1:
        st.header("Generate Chart from Data")
        st.markdown("Enter Python code to generate charts. The code will run safely in Docker.")
        
        # Code input - use a better default example if customer_data.csv is selected
        if selected_dataset == "customer_data.csv":
            default_code = """import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv('customer_data.csv')

# Create a visualization - Age Distribution
plt.figure(figsize=(10, 6))
df['age'].hist(bins=20, edgecolor='black', color='skyblue')
plt.title('Customer Age Distribution')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.grid(True, alpha=0.3)
plt.savefig('temp_code_files/chart.png', dpi=100, bbox_inches='tight')
plt.close()
"""
        else:
            default_code = f"""import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv('{selected_dataset}')

# Create a simple visualization
plt.figure(figsize=(10, 6))
# TODO: Add your visualization code here
# Example: df['column_name'].hist()
# Example: sns.scatterplot(data=df, x='x_col', y='y_col')
plt.title('Chart Title')
plt.savefig('temp_code_files/chart.png')
plt.show()
"""
        
        user_code = st.text_area(
            "Python Code",
            value=st.session_state.get("code", default_code),
            height=300,
            help="Write Python code to generate charts. Use matplotlib or seaborn."
        )
        
        # Generate button
        if st.button("🚀 Execute Code & Generate Chart", type="primary", use_container_width=True):
            if not user_code:
                st.warning("Please enter some code!")
            else:
                with st.spinner("Executing code in Docker... This may take a moment..."):
                    try:
                        # Execute code using codibox
                        result = executor.execute(
                            code=user_code,
                            input_files=[selected_info["file_path"]]
                        )
                        
                        # Display results
                        if result.success:
                            st.success("✅ Code executed successfully!")
                            
                            # Show images
                            if result.images:
                                st.subheader("📊 Generated Charts")
                                for img_path in result.images:
                                    st.image(img_path, use_container_width=True)
                            else:
                                st.info("No images were generated. Make sure to save charts with `plt.savefig('temp_code_files/chart.png')`")
                            
                            # Show execution output
                            if result.markdown:
                                with st.expander("📄 View Execution Output"):
                                    # Process markdown to embed images
                                    processed_markdown = processor.process_markdown(result.markdown)
                                    st.markdown(processed_markdown, unsafe_allow_html=True)
                            
                            # Show CSV files if generated
                            if result.csv_files:
                                st.subheader("📁 Generated Files")
                                for csv_file in result.csv_files:
                                    st.write(f"  - {csv_file}")
                            
                            # Show execution time
                            if result.execution_time:
                                st.caption(f"⏱️ Execution time: {result.execution_time:.2f} seconds")
                        else:
                            st.error("❌ Code execution failed!")
                            if result.stderr:
                                st.code(result.stderr, language="text")
                            if result.markdown:
                                with st.expander("📄 View Error Details"):
                                    st.markdown(result.markdown)
                    
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
                        st.exception(e)
    
    with tab2:
        st.header("Code Examples")
        st.markdown("Click any example to use it in the Chart Generator")
        
        examples = {
            "Histogram": """import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('{dataset}')
plt.figure(figsize=(10, 6))
df['{first_col}'].hist(bins=20, edgecolor='black')
plt.title('Distribution of {first_col}')
plt.xlabel('{first_col}')
plt.ylabel('Frequency')
plt.savefig('temp_code_files/histogram.png')
plt.show()
""",
            "Scatter Plot": """import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('{dataset}')
numeric_cols = df.select_dtypes(include=['number']).columns
if len(numeric_cols) >= 2:
    plt.figure(figsize=(10, 6))
    plt.scatter(df[numeric_cols[0]], df[numeric_cols[1]])
    plt.title(f'{{numeric_cols[0]}} vs {{numeric_cols[1]}}')
    plt.xlabel(numeric_cols[0])
    plt.ylabel(numeric_cols[1])
    plt.savefig('temp_code_files/scatter.png')
    plt.close()
""",
            "Bar Chart": """import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('{dataset}')
# Count values in first categorical column
categorical_cols = df.select_dtypes(include=['object']).columns
if len(categorical_cols) > 0:
    value_counts = df[categorical_cols[0]].value_counts().head(10)
    plt.figure(figsize=(10, 6))
    value_counts.plot(kind='bar')
    plt.title(f'Top 10 values in {{categorical_cols[0]}}')
    plt.xlabel(categorical_cols[0])
    plt.ylabel('Count')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('temp_code_files/bar.png')
    plt.close()
""",
            "Seaborn Heatmap": """import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('{dataset}')
numeric_df = df.select_dtypes(include=['number'])
if len(numeric_df.columns) > 1:
    plt.figure(figsize=(10, 8))
    sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', center=0)
    plt.title('Correlation Heatmap')
    plt.tight_layout()
    plt.savefig('temp_code_files/heatmap.png')
    plt.close()
"""
        }
        
        selected_info = next(d for d in datasets if d["name"] == selected_dataset)
        first_col = selected_info['column_names'][0] if selected_info['column_names'] else 'column'
        
        for example_name, example_code in examples.items():
            col1, col2 = st.columns([4, 1])
            with col1:
                st.write(f"**{example_name}**")
                # Escape braces in f-strings by doubling them, then format with dataset and first_col
                formatted_code = example_code.replace('{dataset}', selected_dataset).replace('{first_col}', first_col)
                st.code(formatted_code, language="python")
            with col2:
                if st.button("Use", key=f"example_{example_name}"):
                    formatted_code = example_code.replace('{dataset}', selected_dataset).replace('{first_col}', first_col)
                    st.session_state.code = formatted_code
                    st.rerun()
    
    with tab3:
        st.header("Dataset Preview")
        
        # Load and display dataset
        try:
            df = pd.read_csv(selected_info["file_path"])
            
            st.subheader(f"Preview: {selected_dataset}")
            st.dataframe(df.head(20), use_container_width=True)
            
            # Statistics
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total Rows", f"{len(df):,}")
            with col2:
                st.metric("Total Columns", len(df.columns))
            with col3:
                st.metric("Memory Usage", f"{df.memory_usage(deep=True).sum() / 1024:.2f} KB")
            
            # Data types
            st.subheader("Data Types")
            dtype_df = pd.DataFrame({
                "Column": df.columns,
                "Type": [str(dtype) for dtype in df.dtypes],
                "Non-Null Count": df.count().values,
                "Null Count": df.isnull().sum().values
            })
            st.dataframe(dtype_df, use_container_width=True)
            
            # Basic statistics for numeric columns
            numeric_cols = df.select_dtypes(include=['number']).columns
            if len(numeric_cols) > 0:
                st.subheader("Numeric Statistics")
                st.dataframe(df[numeric_cols].describe(), use_container_width=True)
        
        except Exception as e:
            st.error(f"Error loading dataset: {str(e)}")

if __name__ == "__main__":
    # Initialize session state
    if "code" not in st.session_state:
        st.session_state.code = ""
    
    main()
