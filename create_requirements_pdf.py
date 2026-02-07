"""
Generate PDF listing all required software for WhatsApp Bulk Sender
"""

from fpdf import FPDF
import os

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 20)
        self.set_text_color(37, 211, 102)  # WhatsApp green
        self.cell(0, 15, 'WhatsApp Bulk Sender', 0, 1, 'C')
        self.set_font('Arial', 'B', 14)
        self.set_text_color(80, 80, 80)
        self.cell(0, 8, 'Required Software & Installation Guide', 0, 1, 'C')
        self.ln(10)
    
    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def section_title(self, title):
        self.set_font('Arial', 'B', 14)
        self.set_fill_color(37, 211, 102)
        self.set_text_color(255, 255, 255)
        self.cell(0, 10, f'  {title}', 0, 1, 'L', fill=True)
        self.ln(3)
        self.set_text_color(0, 0, 0)

    def add_software(self, name, description, link, required=True):
        # Name
        self.set_font('Arial', 'B', 12)
        status = "[REQUIRED]" if required else "[OPTIONAL]"
        self.set_text_color(37, 211, 102) if required else self.set_text_color(255, 165, 0)
        self.cell(25, 7, status, 0, 0)
        self.set_text_color(0, 0, 0)
        self.cell(0, 7, name, 0, 1)
        
        # Description
        self.set_font('Arial', '', 10)
        self.set_text_color(80, 80, 80)
        self.multi_cell(0, 5, description)
        
        # Link
        self.set_font('Arial', 'I', 9)
        self.set_text_color(0, 102, 204)
        self.cell(0, 6, f'Download: {link}', 0, 1, 'L', link=link)
        self.ln(5)

    def add_python_package(self, name, version, description):
        self.set_font('Arial', 'B', 11)
        self.set_text_color(0, 0, 0)
        self.cell(60, 6, name, 0, 0)
        self.set_font('Arial', '', 10)
        self.set_text_color(100, 100, 100)
        self.cell(30, 6, version, 0, 0)
        self.set_text_color(80, 80, 80)
        self.cell(0, 6, description, 0, 1)


# Create PDF
pdf = PDFReport()
pdf.add_page()

# Section 1: Core Software
pdf.section_title('1. CORE SOFTWARE (Must Install)')

pdf.add_software(
    'Python 3.8 or Higher',
    'Python is the programming language required to run this application. Download the latest version (3.11+ recommended). During installation, make sure to check "Add Python to PATH".',
    'https://www.python.org/downloads/'
)

pdf.add_software(
    'Google Chrome Browser',
    'Chrome is required for WhatsApp Web automation. The application uses Selenium to control Chrome browser. Make sure you have the latest version installed.',
    'https://www.google.com/chrome/'
)

pdf.add_software(
    'Git (Optional but Recommended)',
    'Git is useful for downloading and managing the project code. You can skip this if you already have the project files.',
    'https://git-scm.com/downloads/',
    required=False
)

# Section 2: Python Packages
pdf.add_page()
pdf.section_title('2. PYTHON PACKAGES (Auto-Installed)')

pdf.set_font('Arial', 'I', 10)
pdf.set_text_color(80, 80, 80)
pdf.multi_cell(0, 5, 'These packages are automatically installed when you run "pip install -r requirements.txt" or double-click start.bat. Listed here for reference:')
pdf.ln(5)

packages = [
    ('customtkinter', '>=5.2.0', 'Modern UI toolkit for the application interface'),
    ('openpyxl', '>=3.1.2', 'Read/write Excel .xlsx files'),
    ('pandas', '>=2.0.0', 'Data manipulation and Excel/CSV handling'),
    ('selenium', '>=4.15.0', 'Browser automation for WhatsApp Web'),
    ('webdriver-manager', '>=4.0.1', 'Auto-download Chrome WebDriver'),
    ('Pillow', '>=10.0.0', 'Image processing library'),
    ('qrcode', '>=7.4.2', 'QR code generation (for display)'),
]

for name, ver, desc in packages:
    pdf.add_python_package(name, ver, desc)

pdf.ln(10)
pdf.set_font('Arial', 'B', 11)
pdf.cell(0, 7, 'Install Command:', 0, 1)
pdf.set_font('Courier', '', 10)
pdf.set_fill_color(240, 240, 240)
pdf.cell(0, 8, '  pip install -r requirements.txt', 0, 1, fill=True)

# Section 3: Quick Start
pdf.add_page()
pdf.section_title('3. QUICK START GUIDE')

steps = [
    ('Step 1', 'Install Python', 'Download Python from python.org and install it. Check "Add Python to PATH" during installation.'),
    ('Step 2', 'Install Chrome', 'Download and install Google Chrome browser.'),
    ('Step 3', 'Run the Application', 'Double-click start.bat file. It will automatically set up the virtual environment and install all dependencies.'),
    ('Step 4', 'First Time Setup', 'When the app opens, click "Connect WhatsApp" and scan the QR code with your phone.'),
]

for step_num, title, desc in steps:
    pdf.set_font('Arial', 'B', 11)
    pdf.set_text_color(37, 211, 102)
    pdf.cell(20, 7, step_num, 0, 0)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 7, title, 0, 1)
    pdf.set_font('Arial', '', 10)
    pdf.set_text_color(80, 80, 80)
    pdf.multi_cell(0, 5, desc)
    pdf.ln(3)

# Section 4: Troubleshooting
pdf.ln(10)
pdf.section_title('4. TROUBLESHOOTING')

issues = [
    ("'python' is not recognized", "Reinstall Python and check 'Add Python to PATH' option."),
    ("Chrome doesn't open", "Make sure Chrome is installed and up to date."),
    ("pip install fails", "Try running Command Prompt as Administrator."),
    ("QR code not showing", "Wait for Chrome to fully load WhatsApp Web."),
]

for issue, solution in issues:
    pdf.set_font('Arial', 'B', 10)
    pdf.set_text_color(200, 50, 50)
    pdf.cell(0, 6, f'Problem: {issue}', 0, 1)
    pdf.set_font('Arial', '', 10)
    pdf.set_text_color(0, 100, 0)
    pdf.cell(0, 6, f'Solution: {solution}', 0, 1)
    pdf.ln(3)

# Save
output_path = os.path.join(os.path.dirname(__file__), 'Software_Requirements.pdf')
pdf.output(output_path)
print(f"PDF created: {output_path}")
