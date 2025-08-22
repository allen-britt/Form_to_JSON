"""
Test script for the DMV Data Converter.
This script is in the same directory as the converter module to avoid import issues.
"""

import os
import sys
from pathlib import Path

# Add the parent directory to the path so we can import the module
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from dmv_converter.converter import DMVDataConverter

def main():
    print("DMV Data Converter - Test Script")
    print("==============================")
    
    # Initialize the converter
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    
    converter = DMVDataConverter(output_dir=output_dir)
    print(f"Converter initialized. Output directory: {output_dir.absolute()}")
    
    # Test with a sample file
    sample_file = Path("samples/sample_drivers_license.pdf")
    if not sample_file.exists():
        print(f"Error: Sample file not found at {sample_file}")
        return 1
    
    print(f"\nConverting {sample_file} to JSON...")
    result = converter.convert_file_to_json(sample_file)
    
    if result:
        output_file = converter.save_as_json(result)
        print(f"\nConversion successful! Output saved to: {output_file}")
        
        # Print a summary of the conversion
        print("\nConversion Summary:")
        print("-" * 50)
        print(f"Source File: {result['metadata']['source_file']}")
        print(f"File Type: {result['metadata']['file_type']}")
        print(f"Pages: {result['metadata']['page_count']}")
        print(f"File Size: {result['metadata']['file_size_bytes']} bytes")
        print("\nFirst 200 characters of content:")
        print("-" * 50)
        print(result['content']['text'][:200] + "...")
        return 0
    else:
        print("\nConversion failed. Please check the logs for more details.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
