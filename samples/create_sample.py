"""
Simple script to create a basic PDF for testing.
"""

import os
from pathlib import Path

def create_simple_pdf(filename, content):
    """Create a simple PDF with the given content."""
    from io import BytesIO
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import letter
    
    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    p.setFont("Helvetica", 12)
    
    # Add content
    y = 750  # Start near the top of the page
    for line in content.split('\n'):
        p.drawString(50, y, line)
        y -= 15  # Move down for the next line
    
    p.save()
    
    # Write the PDF to a file
    with open(filename, 'wb') as f:
        f.write(buffer.getvalue())
    
    print(f"Created {filename}")

# Create samples directory if it doesn't exist
samples_dir = Path("samples")
samples_dir.mkdir(exist_ok=True)

# Sample driver's license content
drivers_license = """VIRGINIA DRIVER'S LICENSE

License Number: VA12345678
Name: DOE, JOHN A
Address: 123 MAIN ST, ANYTOWN, VA 12345
Date of Birth: 01/15/1985
Issue Date: 01/15/2023
Expiration: 01/15/2031
Class: D
Restrictions: B - Corrective Lenses

THIS IS A SAMPLE DOCUMENT FOR TESTING PURPOSES ONLY
"""

# Sample vehicle registration content
vehicle_reg = """VIRGINIA VEHICLE REGISTRATION

Registration Number: ABC1234
Owner Name: DOE, JOHN A
Address: 123 MAIN ST, ANYTOWN, VA 12345
Make: TOYOTA
Model: CAMRY
Year: 2020
VIN: 4T1BF1FK0HU123456
License Plate: VA-ABC1234
Expiration: 12/31/2024

THIS IS A SAMPLE DOCUMENT FOR TESTING PURPOSES ONLY
"""

# Create the PDFs
create_simple_pdf(samples_dir / "sample_drivers_license.pdf", drivers_license)
create_simple_pdf(samples_dir / "sample_vehicle_registration.pdf", vehicle_reg)

print("\nSample PDFs created in the 'samples' directory.")
