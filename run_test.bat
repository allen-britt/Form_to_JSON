@echo off
echo Running DMV Converter Test...
python -c "print('Python is working!')
import sys
print('Python version:', sys.version)
print('Current directory:', __import__('os').getcwd())
print('\nTrying to import PyPDF2...')
try:
    import PyPDF2
    print('PyPDF2 imported successfully')
    
    print('\nTrying to read PDF...')
    with open('samples/sample_drivers_license.pdf', 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        print(f'PDF has {len(reader.pages)} pages')
        if len(reader.pages) > 0:
            text = reader.pages[0].extract_text()
            print('\nFirst 200 chars of first page:')
            print('-' * 50)
            print(text[:200] if text else 'No text extracted')
            print('-' * 50)
    
except Exception as e:
    print(f'Error: {e}')
    import traceback
    traceback.print_exc()
"
pause
