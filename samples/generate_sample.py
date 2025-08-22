"""
Script to generate sample DMV documents for testing.
"""

import os
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER

# Create samples directory if it doesn't exist
samples_dir = Path("samples")
samples_dir.mkdir(exist_ok=True)

def create_drivers_license():
    """Create a sample driver's license PDF."""
    filename = samples_dir / "sample_drivers_license.pdf"
    doc = SimpleDocTemplate(str(filename), pagesize=letter)
    
    # Create styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'Title',
        parent=styles['Heading1'],
        fontSize=16,
        alignment=TA_CENTER,
        spaceAfter=20
    )
    
    # Content
    elements = []
    
    # Title
    elements.append(Paragraph("VIRGINIA DRIVER'S LICENSE", title_style))
    
    # License Information
    license_data = [
        ["License Number:", "VA12345678"],
        ["Name:", "DOE, JOHN A"],
        ["Address:", "123 MAIN ST, ANYTOWN, VA 12345"],
        ["Date of Birth:", "01/15/1985"],
        ["Issue Date:", "01/15/2023"],
        ["Expiration Date:", "01/15/2031"],
        ["Class:", "D"],
        ["Restrictions:", "B - Corrective Lenses"],
        ["Endorsements:", "NONE"],
        ["Organ Donor:", "YES"],
    ]
    
    # Create table
    table = Table(license_data, colWidths=[150, 300])
    table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 12),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
    ]))
    
    elements.append(table)
    elements.append(Spacer(1, 20))
    
    # Add a notice
    notice = """
    <b>IMPORTANT:</b> This is a sample document for testing purposes only.
    This is not a real driver's license and should not be used for identification.
    """
    elements.append(Paragraph(notice, styles["Normal"]))
    
    # Build the PDF
    doc.build(elements)
    print(f"Created sample driver's license: {filename}")

def create_vehicle_registration():
    """Create a sample vehicle registration PDF."""
    filename = samples_dir / "sample_vehicle_registration.pdf"
    doc = SimpleDocTemplate(str(filename), pagesize=letter)
    
    # Create styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'Title',
        parent=styles['Heading1'],
        fontSize=16,
        alignment=TA_CENTER,
        spaceAfter=20
    )
    
    # Content
    elements = []
    
    # Title
    elements.append(Paragraph("VIRGINIA VEHICLE REGISTRATION", title_style))
    
    # Vehicle Information
    vehicle_data = [
        ["Registration Number:", "ABC1234"],
        ["Owner Name:", "DOE, JOHN A"],
        ["Address:", "123 MAIN ST, ANYTOWN, VA 12345"],
        ["Make:", "TOYOTA"],
        ["Model:", "CAMRY"],
        ["Year:", "2020"],
        ["VIN:", "4T1BF1FK0HU123456"],
        ["License Plate:", "VA-ABC1234"],
        ["Expiration Date:", "12/31/2024"],
        ["Vehicle Class:", "PASSENGER"],
    ]
    
    # Create table
    table = Table(vehicle_data, colWidths=[150, 300])
    table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 12),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
    ]))
    
    elements.append(table)
    elements.append(Spacer(1, 20))
    
    # Add a notice
    notice = """
    <b>IMPORTANT:</b> This is a sample document for testing purposes only.
    This is not a real vehicle registration and should not be used for identification.
    """
    elements.append(Paragraph(notice, styles["Normal"]))
    
    # Build the PDF
    doc.build(elements)
    print(f"Created sample vehicle registration: {filename}")

if __name__ == "__main__":
    create_drivers_license()
    create_vehicle_registration()
    print("\nSample PDFs have been created in the 'samples' directory.")
