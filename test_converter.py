"""
Script to test the DMV Data Converter with sample files.
"""

import json
import os
from pathlib import Path
from dmv_converter.converter import DMVDataConverter

def test_conversion():
    """Test the converter with sample files."""
    # Create output directory
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    
    # Initialize the converter
    converter = DMVDataConverter(output_dir=output_dir)
    
    # Get list of sample files
    sample_files = list(Path("samples").glob("*.*"))
    
    if not sample_files:
        print("No sample files found in the 'samples' directory.")
        return
    
    print(f"Found {len(sample_files)} sample files. Starting conversion...\n")
    
    # Process each sample file
    for sample_file in sample_files:
        print(f"Processing: {sample_file.name}")
        
        # Convert the file
        if sample_file.suffix.lower() == '.pdf':
            result = converter.convert_pdf_to_json(sample_file)
        else:
            # For text files, we'll need to implement text conversion in the converter
            print(f"Skipping {sample_file.name} - Text conversion not yet implemented"
                  " (would be handled by convert_text_to_json method)")
            continue
        
        if result:
            # Save the result
            output_path = converter.save_as_json(result)
            if output_path:
                print(f"  ✓ Successfully converted to: {output_path}")
                
                # Print a preview of the output
                with open(output_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    print("  Preview:")
                    print(f"  - Source: {data['metadata']['source_file']}")
                    print(f"  - Status: {data['metadata']['conversion_status']}")
                    print(f"  - File checksum: {data['metadata']['file_checksum']}")
                    print()
            else:
                print(f"  ✗ Failed to save output for {sample_file.name}")
        else:
            print(f"  ✗ Conversion failed for {sample_file.name}")
    
    print("\nConversion complete. Check the 'output' directory for results.")
    print("Logs are available in 'dmv_converter.log'")

if __name__ == "__main__":
    test_conversion()
