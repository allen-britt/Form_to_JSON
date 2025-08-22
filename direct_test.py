# Direct test of PDF conversion
print("Starting direct test...")

# Basic file check
import os
file_path = r"samples\sample_drivers_license.pdf"
print(f"Checking file: {file_path}")
print(f"File exists: {os.path.exists(file_path)}")
print(f"File size: {os.path.getsize(file_path)} bytes")

# Try to read the PDF directly
try:
    import PyPDF2
    print("PyPDF2 imported successfully")
    
    with open(file_path, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        print(f"PDF has {len(reader.pages)} pages")
        
        # Try to extract text from first page
        if len(reader.pages) > 0:
            page = reader.pages[0]
            text = page.extract_text()
            print("\nFirst page text (first 200 chars):")
            print("-" * 50)
            print(text[:200])
            print("-" * 50)
            
except Exception as e:
    print(f"Error processing PDF: {e}")
    import traceback
    traceback.print_exc()

print("\nTest complete.")
