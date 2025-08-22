"""
Tests for the VA DMV Data Conversion Tool.
"""

import os
import json
import pytest
from pathlib import Path
from unittest.mock import patch, MagicMock

from dmv_converter.converter import DMVDataConverter, OUTPUT_SCHEMA

# Test data directory
TEST_DATA_DIR = Path(__file__).parent / "test_data"

# Create test data directory if it doesn't exist
TEST_DATA_DIR.mkdir(exist_ok=True)

# Sample PDF content for testing
SAMPLE_PDF_CONTENT = """
VA DMV Test Document
===================

Customer Information:
- Name: John Doe
- License: VA12345678
- Issue Date: 2023-01-15
- Expiry: 2028-01-15

Vehicle Information:
- Make: Toyota
- Model: Camry
- Year: 2020
- VIN: 4T1BF1FK0HU123456
"""

# Create a sample PDF file for testing
@pytest.fixture(scope="module")
def sample_pdf():
    """Create a sample PDF file for testing."""
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import letter
    
    pdf_path = TEST_DATA_DIR / "test_document.pdf"
    c = canvas.Canvas(str(pdf_path), pagesize=letter)
    width, height = letter
    
    # Add text to the PDF
    text = c.beginText(50, height - 50)
    for line in SAMPLE_PDF_CONTENT.split('\n'):
        text.textLine(line)
    c.drawText(text)
    c.save()
    
    yield pdf_path
    
    # Cleanup
    if pdf_path.exists():
        pdf_path.unlink()

@pytest.fixture
def converter(tmp_path):
    """Create a converter instance with a temporary output directory."""
    return DMVDataConverter(output_dir=tmp_path)

def test_converter_initialization(converter, tmp_path):
    """Test that the converter initializes correctly."""
    assert converter.output_dir == tmp_path
    assert (tmp_path).exists()
    assert len(converter.audit_log) == 0

def test_convert_pdf_to_json(converter, sample_pdf, tmp_path):
    """Test converting a PDF file to JSON."""
    # Convert the PDF
    result = converter.convert_pdf_to_json(sample_pdf)
    
    # Check the result
    assert result is not None
    assert "metadata" in result
    assert "content" in result
    assert result["metadata"]["source_file"] == "test_document.pdf"
    assert result["metadata"]["conversion_status"] == "SUCCESS"
    
    # Check content extraction
    content = result["content"]
    assert "text" in content
    assert "John Doe" in content["text"]
    assert "Toyota Camry" in content["text"]
    
    # Check audit log
    assert len(converter.audit_log) > 0
    assert any(entry["status"] == "CONVERSION_COMPLETED" for entry in converter.audit_log)

def test_save_as_json(converter, sample_pdf, tmp_path):
    """Test saving the conversion result to a JSON file."""
    # First convert the PDF
    result = converter.convert_pdf_to_json(sample_pdf)
    
    # Save the result
    output_path = converter.save_as_json(result)
    
    # Check the output file
    assert output_path is not None
    assert output_path.exists()
    
    # Verify the JSON content
    with open(output_path, 'r', encoding='utf-8') as f:
        saved_data = json.load(f)
    
    assert saved_data["metadata"]["source_file"] == "test_document.pdf"
    assert "VA DMV Test Document" in saved_data["content"]["text"]

def test_invalid_file_handling(converter, tmp_path):
    """Test handling of non-existent files."""
    result = converter.convert_pdf_to_json(tmp_path / "nonexistent.pdf")
    assert result is None
    
    # Check that we have an error in the audit log
    assert any(entry["status"] == "CONVERSION_FAILED" for entry in converter.audit_log)

@patch('PyPDF2.PdfReader')
def test_pdf_extraction_error(mock_pdf_reader, converter, tmp_path):
    """Test handling of PDF extraction errors."""
    # Configure the mock to raise an exception
    mock_pdf_reader.side_effect = Exception("Test error")
    
    # Create a dummy file
    test_file = tmp_path / "test.pdf"
    test_file.write_text("dummy content")
    
    # Try to convert
    result = converter.convert_pdf_to_json(test_file)
    
    # Should return None on error
    assert result is None
    
    # Should have logged the error
    assert any(entry["status"] == "CONVERSION_FAILED" for entry in converter.audit_log)
    assert any("Test error" in entry.get("message", "") for entry in converter.audit_log)
