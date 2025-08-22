"""
Core conversion functionality for VA DMV Data Conversion Tool.
Handles secure conversion of various file types to JSON format.
"""

import json
import logging
import os
import hashlib
from pathlib import Path
from typing import Dict, Any, Optional, List, Union
from datetime import datetime

import PyPDF2
from jsonschema import validate, ValidationError

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('dmv_converter.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class DMVDataConverter:
    """Main class for handling secure data conversion."""
    
    def __init__(self, output_dir: str = 'output'):
        """Initialize the converter with output directory."""
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True, parents=True)
        self.audit_log = []
        
        logger.info(f"Initialized DMVDataConverter with output directory: {self.output_dir.absolute()}")
    
    def _get_file_extension(self, file_path: Union[str, Path]) -> str:
        """Get the lowercase file extension without the dot."""
        return Path(file_path).suffix.lower().lstrip('.')
    
    def _calculate_checksum(self, file_path: Union[str, Path]) -> str:
        """Calculate SHA-256 checksum of a file."""
        file_path = Path(file_path)
        sha256_hash = hashlib.sha256()
        
        with open(file_path, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
                
        return sha256_hash.hexdigest()
    
    def _log_operation(self, operation: str, status: str, details: str = "") -> None:
        """Log an operation to the audit log."""
        log_entry = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "operation": operation,
            "status": status,
            "details": details
        }
        self.audit_log.append(log_entry)
        logger.info(f"{operation.upper()} - {status}: {details}")
    
    def convert_file_to_json(self, file_path: Union[str, Path]) -> Optional[Dict[str, Any]]:
        """Convert a file to JSON format based on its type."""
        file_path = Path(file_path)
        if not file_path.exists():
            self._log_operation("file_conversion", "failed", f"File not found: {file_path}")
            return None
            
        file_extension = self._get_file_extension(file_path)
        
        if file_extension == 'pdf':
            return self._convert_pdf_to_json(file_path)
        else:
            return self._convert_text_file_to_json(file_path)
    
    def _convert_pdf_to_json(self, pdf_path: Path) -> Optional[Dict[str, Any]]:
        """Convert a PDF file to JSON format with metadata."""
        try:
            self._log_operation("file_conversion", "started", f"Processing PDF: {pdf_path.name}")
            
            # Calculate file checksum
            file_checksum = self._calculate_checksum(pdf_path)
            
            # Read PDF content
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text_content = []
                
                for page_num in range(len(pdf_reader.pages)):
                    try:
                        page = pdf_reader.pages[page_num]
                        text_content.append(page.extract_text() or "")
                    except Exception as e:
                        logger.warning(f"Error extracting text from page {page_num + 1}: {e}")
                        text_content.append("")  # Add empty string for failed pages
            
            # Prepare output structure
            result = {
                "metadata": {
                    "source_file": str(pdf_path.name),
                    "file_type": "application/pdf",
                    "conversion_timestamp": datetime.utcnow().isoformat() + "Z",
                    "file_checksum": file_checksum,
                    "conversion_status": "SUCCESS",
                    "page_count": len(pdf_reader.pages),
                    "file_size_bytes": os.path.getsize(pdf_path)
                },
                "content": {
                    "text": "\n\n".join(text_content),
                    "pages": [{"page_number": i+1, "content": text} 
                             for i, text in enumerate(text_content) if text.strip()]
                }
            }
            
            self._log_operation("file_conversion", "completed", 
                              f"Successfully converted {pdf_path.name} ({len(pdf_reader.pages)} pages)")
            
            return result
            
        except Exception as e:
            error_msg = f"Error converting PDF {pdf_path}: {str(e)}"
            logger.error(error_msg, exc_info=True)
            self._log_operation("file_conversion", "failed", error_msg)
            return None
    
    def _convert_text_file_to_json(self, file_path: Path) -> Optional[Dict[str, Any]]:
        """Convert a text file to JSON format with metadata."""
        try:
            self._log_operation("file_conversion", "started", f"Processing text file: {file_path.name}")
            
            # Calculate file checksum
            file_checksum = self._calculate_checksum(file_path)
            
            # Read file content
            with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
                content = f.read()
            
            # Prepare output structure
            result = {
                "metadata": {
                    "source_file": str(file_path.name),
                    "file_type": "text/plain",
                    "conversion_timestamp": datetime.utcnow().isoformat() + "Z",
                    "file_checksum": file_checksum,
                    "conversion_status": "SUCCESS",
                    "file_size_bytes": os.path.getsize(file_path)
                },
                "content": {
                    "text": content,
                    "lines": [{"line_number": i+1, "content": line} 
                             for i, line in enumerate(content.splitlines()) if line.strip()]
                }
            }
            
            self._log_operation("file_conversion", "completed", 
                              f"Successfully converted {file_path.name}")
            
            return result
            
        except Exception as e:
            error_msg = f"Error converting text file {file_path}: {str(e)}"
            logger.error(error_msg, exc_info=True)
            self._log_operation("file_conversion", "failed", error_msg)
            return None
    
    def save_as_json(self, data: Dict[str, Any], filename: str = None) -> Optional[Path]:
        """Save the conversion result to a JSON file."""
        try:
            if not data or not isinstance(data, dict):
                raise ValueError("Invalid data format")
            
            # Generate filename if not provided
            if not filename:
                source_name = data.get('metadata', {}).get('source_file', 'output')
                filename = f"{Path(source_name).stem}.json"
            
            output_path = self.output_dir / filename
            
            # Ensure the output directory exists
            self.output_dir.mkdir(exist_ok=True, parents=True)
            
            # Save the JSON file
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            self._log_operation("file_save", "success", f"Saved output to {output_path}")
            return output_path
            
        except Exception as e:
            error_msg = f"Error saving JSON file: {str(e)}"
            logger.error(error_msg, exc_info=True)
            self._log_operation("file_save", "failed", error_msg)
            return None
