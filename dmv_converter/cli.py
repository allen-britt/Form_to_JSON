"""
Command-line interface for VA DMV Data Conversion Tool.
"""

import argparse
import json
import logging
import sys
from pathlib import Path
from typing import List, Optional

from .converter import DMVDataConverter

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('dmv_converter.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

def parse_arguments() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description='VA DMV Data Conversion Tool - Convert PDF and text files to JSON format.'
    )
    
    parser.add_argument(
        'input_files',
        nargs='+',
        help='Input file(s) to process (PDF or text)'
    )
    
    parser.add_argument(
        '-o', '--output-dir',
        default='output',
        help='Output directory for JSON files (default: output/)'
    )
    
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose output'
    )
    
    parser.add_argument(
        '--version',
        action='version',
        version='VA DMV Data Converter v0.1.0'
    )
    
    return parser.parse_args()

def main():
    """Main entry point for the CLI."""
    args = parse_arguments()
    
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    # Initialize the converter
    try:
        converter = DMVDataConverter(output_dir=args.output_dir)
    except Exception as e:
        logger.error(f"Failed to initialize converter: {e}")
        return 1
    
    # Process each input file
    success_count = 0
    for input_file in args.input_files:
        input_path = Path(input_file)
        if not input_path.exists():
            logger.error(f"File not found: {input_path}")
            continue
            
        try:
            # Convert the file
            result = converter.convert_pdf_to_json(input_path)
            
            if result:
                # Save the result
                output_path = converter.save_as_json(result)
                if output_path:
                    logger.info(f"Successfully converted: {input_path} -> {output_path}")
                    success_count += 1
                else:
                    logger.error(f"Failed to save output for: {input_path}")
            else:
                logger.error(f"Conversion failed for: {input_path}")
                
        except Exception as e:
            logger.error(f"Error processing {input_path}: {e}", exc_info=args.verbose)
    
    # Print summary
    total_files = len(args.input_files)
    logger.info(f"\nConversion complete. Processed {success_count} of {total_files} files successfully.")
    
    if success_count < total_files:
        logger.warning(f"{total_files - success_count} files could not be processed. Check the logs for details.")
    
    return 0 if success_count == total_files else 1

if __name__ == "__main__":
    sys.exit(main())
