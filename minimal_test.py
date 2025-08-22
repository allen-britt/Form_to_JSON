"""
Minimal test for the DMV Data Converter.
"""

import sys
from pathlib import Path

# Print Python version and paths for debugging
print("Python version:", sys.version)
print("Current directory:", Path.cwd())
print("Python path:", sys.path)

# Try to import the converter
try:
    from dmv_converter.converter import DMVDataConverter
    print("✅ Successfully imported DMVDataConverter")
except ImportError as e:
    print(f"❌ Failed to import DMVDataConverter: {e}")
    print("Make sure you're running this from the project root directory")
    sys.exit(1)

# Test file path
test_file = Path("samples/sample_drivers_license.pdf")
if not test_file.exists():
    print(f"❌ Test file not found: {test_file}")
    sys.exit(1)

print(f"\nTesting with file: {test_file}")
print(f"File exists: {test_file.exists()}")
print(f"File size: {test_file.stat().st_size} bytes")

# Initialize the converter
try:
    converter = DMVDataConverter(output_dir="output")
    print("✅ Successfully initialized DMVDataConverter"
except Exception as e:
    print(f"❌ Failed to initialize DMVDataConverter: {e}")
    sys.exit(1)

# Try to convert the file
try:
    print("\nAttempting to convert file...")
    result = converter.convert_file_to_json(test_file)
    
    if result:
        print("✅ File converted successfully!")
        print(f"Source file: {result['metadata']['source_file']}")
        print(f"Pages: {result['metadata'].get('page_count', 'N/A')}")
        print(f"Content length: {len(result['content']['text'])} characters")
        
        # Save the result
        output_file = converter.save_as_json(result)
        if output_file:
            print(f"✅ Output saved to: {output_file}")
        else:
            print("❌ Failed to save output file")
    else:
        print("❌ Conversion returned None")
        
except Exception as e:
    print(f"❌ Error during conversion: {e}")
    import traceback
    traceback.print_exc()
