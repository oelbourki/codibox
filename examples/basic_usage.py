"""
Basic usage examples for Codibox
"""

from codibox import DockerCodeExecutor, ImageProcessor

def example_simple_chart():
    """Generate a simple chart."""
    executor = DockerCodeExecutor()
    
    code = """
    import matplotlib.pyplot as plt
    import numpy as np
    
    x = np.linspace(0, 10, 100)
    y = np.sin(x)
    
    plt.figure(figsize=(10, 6))
    plt.plot(x, y)
    plt.title('Sine Wave')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.savefig('temp_code_files/sine_wave.png')
    plt.show()
    """
    
    result = executor.execute(code)
    
    if result.success:
        print(f"✅ Success! Generated {len(result.images)} images")
        print(f"⏱️  Execution time: {result.execution_time:.2f}s")
        for img in result.images:
            print(f"  📊 {img}")
    else:
        print(f"❌ Failed: {result.stderr}")

def example_with_data_file():
    """Execute code with a data file."""
    executor = DockerCodeExecutor()
    
    code = """
    import pandas as pd
    import matplotlib.pyplot as plt
    
    df = pd.read_csv('customer_data.csv')
    plt.hist(df['age'], bins=20, edgecolor='black')
    plt.title('Customer Age Distribution')
    plt.xlabel('Age')
    plt.ylabel('Frequency')
    plt.savefig('temp_code_files/age_dist.png')
    plt.show()
    
    print(f"Total customers: {len(df)}")
    print(f"Average age: {df['age'].mean():.2f}")
    """
    
    result = executor.execute(
        code=code,
        input_files=["datasets/customer_data.csv"]
    )
    
    print(f"Markdown output:\n{result.markdown[:500]}...")

def example_multiple_charts():
    """Generate multiple charts."""
    executor = DockerCodeExecutor()
    
    code = """
    import matplotlib.pyplot as plt
    import numpy as np
    
    # Chart 1
    plt.figure(figsize=(10, 6))
    plt.plot([1, 2, 3, 4], [1, 4, 9, 16])
    plt.title('Chart 1: Quadratic')
    plt.savefig('temp_code_files/chart1.png')
    plt.close()
    
    # Chart 2
    plt.figure(figsize=(10, 6))
    plt.bar(['A', 'B', 'C'], [10, 20, 15])
    plt.title('Chart 2: Bar Chart')
    plt.savefig('temp_code_files/chart2.png')
    plt.close()
    
    print("Generated 2 charts")
    """
    
    result = executor.execute(code)
    print(f"Generated {len(result.images)} charts:")
    for img in result.images:
        print(f"  - {img}")

def example_with_image_processing():
    """Process images and embed in markdown."""
    executor = DockerCodeExecutor()
    processor = ImageProcessor()
    
    code = """
    import matplotlib.pyplot as plt
    plt.plot([1, 2, 3, 4, 5])
    plt.savefig('temp_code_files/chart.png')
    plt.show()
    """
    
    result = executor.execute(code)
    
    if result.success:
        # Process markdown to embed images
        processed_markdown = processor.process_markdown(result.markdown)
        
        # Or get images as HTML
        images_html = processor.get_all_images_html()
        
        print("Processed markdown with embedded images:")
        print(processed_markdown[:200])

if __name__ == "__main__":
    print("="*70)
    print("Codibox Examples")
    print("="*70)
    
    print("\n1. Simple Chart:")
    example_simple_chart()
    
    print("\n2. With Data File:")
    example_with_data_file()
    
    print("\n3. Multiple Charts:")
    example_multiple_charts()
    
    print("\n4. Image Processing:")
    example_with_image_processing()
