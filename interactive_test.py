"""
Interactive test for the DMV Data Converter.
"""

import sys
from pathlib import Path

# Add the current directory to the Python path
sys.path.insert(0, str(Path(__file__).parent.absolute()))

# Now import the converter
from dmv_converter.converter import DMVDataConverter

def print_header():
    print("\n" + "="*50)
    print("DMV Data Converter - Interactive Test")
    print("="*50)

def test_conversion(file_path):
    """Test the conversion of a single file."""
    print(f"\nTesting file: {file_path}")
    print("-" * 30)
    
    # Initialize the converter
    converter = DMVDataConverter(output_dir="output")
    
    # Convert the file
    print("Converting file...")
    result = converter.convert_file_to_json(file_path)
    
    if not result:
        print("❌ Conversion failed!")
        return False
    
    # Save the result
    output_file = converter.save_as_json(result)
    if not output_file:
        print("❌ Failed to save output file!")
        return False
    
    print(f"✅ Success! Output saved to: {output_file}")
    
    # Print some metadata
    print("\nMetadata:")
    print(f"  - Source file: {result['metadata']['source_file']}")
    print(f"  - File type: {result['metadata']['file_type']}")
    print(f"  - File size: {result['metadata']['file_size_bytes']} bytes")
    
    if 'page_count' in result['metadata']:
        print(f"  - Pages: {result['metadata']['page_count']}")
    
    # Print a preview of the content
    content_preview = result['content']['text'][:200].replace('\n', ' ')
    print(f"\nContent preview: {content_preview}...")
    
    return True

def main():
    print_header()
    
    # Get a list of sample files
    samples_dir = Path("samples")
    sample_files = list(samples_dir.glob("*.*"))
    
    if not sample_files:
        print("No sample files found in the 'samples' directory.")
        return
    
    # Print menu
    print("\nAvailable sample files:")
    for i, file in enumerate(sample_files, 1):
        print(f"  {i}. {file.name}")
    
    print("\nEnter the number of the file to test (or 'q' to quit):")
    
    while True:
        choice = input("> ").strip().lower()
        
        if choice == 'q':
            print("\nGoodbye!")
            break
        
        try:
            index = int(choice) - 1
            if 0 <= index < len(sample_files):
                test_conversion(sample_files[index])
            else:
                print(f"Please enter a number between 1 and {len(sample_files)} or 'q' to quit.")
        except ValueError:
            print("Please enter a valid number or 'q' to quit.")
        
        print("\nTest another file? (enter number or 'q' to quit):")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        import traceback
        traceback.print_exc()
