"""
Simple test script for the DMV Data Converter.
"""

import sys
from pathlib import Path
from dmv_converter.converter import DMVDataConverter

def main():
    print("VA DMV Data Converter - Simple Test")
    print("================================")
    
    # Set up paths
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    
    # Create a sample text file
    sample_text = """
    VIRGINIA DRIVER'S LICENSE - SAMPLE
    
    Name: DOE, JOHN A
    License: VA12345678
    Issue Date: 01/15/2023
    Expiry: 01/15/2031
    Class: D
    Restrictions: B - Corrective Lenses
    """
    
    test_file = output_dir / "test_license.txt"
    with open(test_file, 'w') as f:
        f.write(sample_text)
    
    print(f"Created test file: {test_file}")
    
    # Initialize the converter
    try:
        print("\nInitializing converter...")
        converter = DMVDataConverter(output_dir=output_dir)
        print("Converter initialized successfully!")
        
        # Print converter attributes
        print("\nConverter details:")
        print(f"Output directory: {converter.output_dir.absolute()}")
        print(f"Audit log entries: {len(converter.audit_log)}")
        
    except Exception as e:
        print(f"\nError initializing converter: {e}")
        print("\nMake sure you've installed the package in development mode:")
        print("  pip install -e .")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
