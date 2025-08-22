"""
Quick test of the DMV Data Converter with a sample file.
"""

from dmv_converter.converter import DMVDataConverter

# Initialize the converter
converter = DMVDataConverter(output_dir='output')

# Convert a sample file
input_file = 'samples/sample_drivers_license.pdf'
print(f"Converting {input_file} to JSON...")

# Convert the file
result = converter.convert_file_to_json(input_file)

if result:
    # Save the result
    output_file = converter.save_as_json(result)
    print(f"Success! Output saved to: {output_file}")
    print("\nSample of the converted data:")
    print("-" * 50)
    print(f"File: {result['metadata']['source_file']}")
    print(f"Type: {result['metadata']['file_type']}")
    print(f"Pages: {result['metadata']['page_count']}")
    print("\nFirst 200 characters of content:")
    print("-" * 50)
    print(result['content']['text'][:200] + "...")
else:
    print("Failed to convert the file. Please check the logs.")
