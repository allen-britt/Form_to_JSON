@echo off
setlocal

set LOG_FILE=test_output.txt
echo Running DMV Converter Test... > %LOG_FILE%
echo Test started at: %date% %time% >> %LOG_FILE%
echo. >> %LOG_FILE%

python -c "
import sys
import os

def log(message):
    print(message)
    with open('test_output.txt', 'a', encoding='utf-8') as f:
        f.write(message + '\n')

log('Python is working!')
log(f'Python version: {sys.version}')
log(f'Current directory: {os.getcwd()}')
log('')

log('Trying to import PyPDF2...')
try:
    import PyPDF2
    log('PyPDF2 imported successfully')
    
    log('\nTrying to read PDF...')
    pdf_path = os.path.join('samples', 'sample_drivers_license.pdf')
    log(f'Looking for PDF at: {os.path.abspath(pdf_path)}')
    log(f'File exists: {os.path.exists(pdf_path)}')
    
    if os.path.exists(pdf_path):
        log(f'File size: {os.path.getsize(pdf_path)} bytes')
        
        with open(pdf_path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            log(f'PDF has {len(reader.pages)} pages')
            
            if len(reader.pages) > 0:
                text = reader.pages[0].extract_text()
                log('\nFirst 200 chars of first page:')
                log('-' * 50)
                log(text[:200] if text else 'No text extracted')
                log('-' * 50)
    else:
        log('Error: PDF file not found')
        
except Exception as e:
    log(f'Error: {e}')
    import traceback
    log('\nTraceback:')
    log(traceback.format_exc())
"

echo. >> %LOG_FILE%
echo Test completed at: %date% %time% >> %LOG_FILE%

echo.
echo Test completed. Check the file %LOG_FILE% for the results.
pause
