"""
Simple script to test the DMV Data Converter with a sample PDF file.
"""

import sys
from pathlib import Path

# Add the current directory to the Python path
sys.path.insert(0, str(Path(__file__).parent.absolute()))

from dmv_converter.converter import DMVDataConverter

def main():
    print("DMV Data Converter - Simple Test")
    print("==============================")
    
    # Set up paths
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    
    # Initialize the converter
    converter = DMVDataConverter(output_dir=output_dir)
    print(f"Converter initialized. Output directory: {output_dir.absolute()}")
    
    # Test with a sample file
    sample_file = Path("samples") / "sample_drivers_license.pdf"
    if not sample_file.exists():
        print(f"Error: Sample file not found at {sample_file}")
        return 1
    
    print(f"\nConverting {sample_file} to JSON...")
    
    # Convert the file
    result = converter.convert_file_to_json(sample_file)
    
    if result:
        # Save the result
        output_file = converter.save_as_json(result)
        print(f"\nSuccess! Output saved to: {output_file}")
        
        # Print a summary
        print("\nConversion Summary:")
        print("-" * 50)
        print(f"Source File: {result['metadata']['source_file']}")
        print(f"File Type: {result['metadata']['file_type']}")
        print(f"Pages: {result['metadata']['page_count']}")
        print(f"File Size: {result['metadata']['file_size_bytes']} bytes")
        
        # Print first 200 characters of content
        print("\nFirst 200 characters of content:")
        print("-" * 50)
        print(result['content']['text'][:200] + "...")
        return 0
    else:
        print("\nConversion failed. Please check the logs for more details.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
