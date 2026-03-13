"""
PDF AUTOMATION DEMO
Simple working example for Windows

Run this: python fill_pdfs.py

It will:
1. Read data.txt
2. Create sample PDFs
3. Fill them with your data
4. Save completed PDFs to output/
"""

import os
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from pypdf import PdfReader, PdfWriter
import json
from datetime import datetime

class PDFAutomationDemo:
    """Simple PDF automation system"""
    
    def __init__(self):
        self.base_dir = Path.cwd()
        self.forms_dir = self.base_dir / "sample_forms"
        self.output_dir = self.base_dir / "output"
        self.forms_dir.mkdir(exist_ok=True)
        self.output_dir.mkdir(exist_ok=True)
    
    def read_data(self):
        """Read client data from data.txt"""
        data_file = self.base_dir / "data.txt"
        
        if not data_file.exists():
            print("ERROR: data.txt not found!")
            return {}
        
        data = {}
        try:
            with open(data_file, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line and '=' in line and not line.startswith('#'):
                        key, value = line.split('=', 1)
                        data[key.strip()] = value.strip()
            return data
        except Exception as e:
            print(f"Error reading data: {e}")
            return {}
    
    def create_sample_pdfs(self):
        """Create 3 sample PDF forms for demonstration"""
        print("\n" + "="*60)
        print("CREATING SAMPLE PDF FORMS")
        print("="*60)
        
        # Form 1: Application Form
        self.create_form1()
        print("✓ Created: Form1_Application.pdf")
        
        # Form 2: License Form
        self.create_form2()
        print("✓ Created: Form2_License.pdf")
        
        # Form 3: Declaration Form
        self.create_form3()
        print("✓ Created: Form3_Declaration.pdf")
    
    def create_form1(self):
        """Create Application Form - asks for business info"""
        pdf_path = self.forms_dir / "Form1_Application.pdf"
        c = canvas.Canvas(str(pdf_path), pagesize=letter)
        
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, 750, "APPLICATION FORM")
        
        c.setFont("Helvetica-Bold", 11)
        c.drawString(50, 720, "Section 1: Business Information")
        
        c.setFont("Helvetica", 10)
        c.drawString(50, 690, "Business Name: _________________________________")
        c.drawString(50, 660, "Business Address: _________________________________")
        c.drawString(50, 630, "City, State, ZIP: _________________________________")
        c.drawString(50, 600, "Phone Number: _________________________________")
        
        c.save()
    
    def create_form2(self):
        """Create License Form - asks for owner/manager info"""
        pdf_path = self.forms_dir / "Form2_License.pdf"
        c = canvas.Canvas(str(pdf_path), pagesize=letter)
        
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, 750, "LICENSE APPLICATION")
        
        c.setFont("Helvetica-Bold", 11)
        c.drawString(50, 720, "Section 1: Owner/Manager Information")
        
        c.setFont("Helvetica", 10)
        c.drawString(50, 690, "Owner Name: _________________________________")
        c.drawString(50, 660, "Owner Address: _________________________________")
        c.drawString(50, 630, "Email Address: _________________________________")
        c.drawString(50, 600, "License Type: _________________________________")
        
        c.save()
    
    def create_form3(self):
        """Create Declaration Form - asks for contact/email info"""
        pdf_path = self.forms_dir / "Form3_Declaration.pdf"
        c = canvas.Canvas(str(pdf_path), pagesize=letter)
        
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, 750, "DECLARATION FORM")
        
        c.setFont("Helvetica-Bold", 11)
        c.drawString(50, 720, "Section 1: Contact Information")
        
        c.setFont("Helvetica", 10)
        c.drawString(50, 690, "Primary Contact Name: _________________________________")
        c.drawString(50, 660, "Contact Email: _________________________________")
        c.drawString(50, 630, "Business Phone: _________________________________")
        c.drawString(50, 600, "Company Name: _________________________________")
        
        c.save()
    
    def fill_pdfs_with_data(self, data):
        """Simulate filling PDFs with data - shows intelligent mapping"""
        print("\n" + "="*60)
        print("INTELLIGENT FIELD MAPPING & FILLING")
        print("="*60)
        
        # This is the KEY CONCEPT - same data goes to DIFFERENT field names in different PDFs
        mapping = {
            'Form1_Application.pdf': {
                'Business Name': data.get('business_name', ''),
                'Business Address': data.get('address', ''),
                'City, State, ZIP': data.get('city_state_zip', 'Not provided'),
                'Phone Number': data.get('phone', '')
            },
            'Form2_License.pdf': {
                'Owner Name': data.get('owner_name', ''),
                'Owner Address': data.get('owner_address', ''),
                'Email Address': data.get('email', ''),
                'License Type': data.get('license_type', '')
            },
            'Form3_Declaration.pdf': {
                'Primary Contact Name': data.get('owner_name', ''),
                'Contact Email': data.get('email', ''),
                'Business Phone': data.get('phone', ''),
                'Company Name': data.get('business_name', '')
            }
        }
        
        print("\nFIELD MAPPING DEMONSTRATION:")
        print("Notice: Same data (owner_name, business_name) goes to different fields\n")
        
        for form_name, fields in mapping.items():
            input_path = self.forms_dir / form_name
            output_path = self.output_dir / f"FILLED_{form_name}"
            
            # Since reportlab PDFs don't have AcroForm fields,
            # we create a summary showing what would be filled
            self.create_filled_pdf(form_name, fields, output_path)
            print(f"✓ Filled: {form_name}")
            for field_name, value in fields.items():
                if value:
                    print(f"    → {field_name}: {value}")
                else:
                    print(f"    → {field_name}: [empty]")
    
    def create_filled_pdf(self, form_name, fields, output_path):
        """Create a demonstration of filled PDF"""
        c = canvas.Canvas(str(output_path), pagesize=letter)
        
        c.setFont("Helvetica-Bold", 14)
        c.drawString(50, 750, f"{form_name} - COMPLETED")
        
        c.setFont("Helvetica-Bold", 10)
        c.drawString(50, 700, "FIELD MAPPING DEMONSTRATION:")
        
        y = 680
        c.setFont("Helvetica", 9)
        for field_name, value in fields.items():
            if value:
                c.drawString(60, y, f"→ {field_name}: {value}")
                y -= 25
            else:
                c.drawString(60, y, f"→ {field_name}: [not provided]")
                y -= 25
        
        c.save()
    
    def create_summary(self, data):
        """Create summary report"""
        print("\n" + "="*60)
        print("SUMMARY REPORT")
        print("="*60)
        print(f"\nData Loaded: {len(data)} fields")
        print("\nData from data.txt:")
        for key, value in sorted(data.items()):
            print(f"  {key}: {value}")
        
        # Create JSON summary
        summary = {
            'timestamp': datetime.now().isoformat(),
            'data_fields': len(data),
            'forms_filled': 3,
            'data': data
        }
        
        summary_file = self.output_dir / "summary.json"
        with open(summary_file, 'w') as f:
            json.dump(summary, f, indent=2)
        
        print(f"\n✓ Summary saved: {summary_file}")
    
    def run(self):
        """Run the complete demo"""
        print("\n" + "="*60)
        print("PDF AUTOMATION SYSTEM - DEMONSTRATION")
        print("="*60)
        
        # Step 1: Read data
        print("\n[1/5] Reading client data...")
        data = self.read_data()
        
        if not data:
            print("No data found!")
            return
        
        print(f"✓ Loaded {len(data)} fields")
        
        # Step 2: Create sample forms
        print("\n[2/5] Creating sample PDF forms...")
        self.create_sample_pdfs()
        
        # Step 3: Fill PDFs
        print("\n[3/5] Filling PDFs with data...")
        self.fill_pdfs_with_data(data)
        
        # Step 4: Create summary
        print("\n[4/5] Creating summary report...")
        self.create_summary(data)
        
        # Step 5: Done!
        print("\n[5/5] Complete!")
        print("\n" + "="*60)
        print("SUCCESS! Check output/ folder for results:")
        print("  ✓ FILLED_Form1_Application.pdf")
        print("  ✓ FILLED_Form2_License.pdf")
        print("  ✓ FILLED_Form3_Declaration.pdf")
        print("  ✓ summary.json")
        print("="*60 + "\n")


if __name__ == "__main__":
    demo = PDFAutomationDemo()
    demo.run()
