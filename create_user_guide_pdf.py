"""
Compact 3-Page User Guide with Images - WhatsApp Bulk Sender
"""

from fpdf import FPDF
from PIL import Image
import os

class CompactGuidePDF(FPDF):
    def footer(self):
        self.set_y(-10)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'WhatsApp Bulk Sender - User Guide | Page {self.page_no()}/3', 0, 0, 'C')

    def green_header(self, text):
        self.set_font('Arial', 'B', 14)
        self.set_fill_color(37, 211, 102)
        self.set_text_color(255, 255, 255)
        self.cell(0, 8, f' {text}', 0, 1, 'L', fill=True)
        self.ln(2)
        self.set_text_color(0, 0, 0)

    def mini_header(self, text):
        self.set_font('Arial', 'B', 10)
        self.set_text_color(37, 211, 102)
        self.cell(0, 5, text, 0, 1)
        self.set_text_color(50, 50, 50)

    def text_small(self, text):
        self.set_font('Arial', '', 9)
        self.set_text_color(50, 50, 50)
        self.multi_cell(0, 4, text)

    def bullet_small(self, text):
        self.set_font('Arial', '', 9)
        self.set_text_color(50, 50, 50)
        self.cell(5, 4, '-', 0, 0)
        self.multi_cell(0, 4, text)

    def tip(self, text):
        self.set_fill_color(230, 250, 235)
        self.set_font('Arial', 'B', 8)
        self.set_text_color(0, 100, 50)
        self.cell(12, 4, ' TIP:', 0, 0, fill=True)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 4, f' {text}', 0, 1, fill=True)
        self.ln(1)

    def warn(self, text):
        self.set_fill_color(255, 245, 230)
        self.set_font('Arial', 'B', 8)
        self.set_text_color(180, 100, 0)
        self.cell(20, 4, ' WARNING:', 0, 0, fill=True)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(100, 60, 0)
        self.cell(0, 4, f' {text}', 0, 1, fill=True)
        self.ln(1)


def convert_to_jpg(png_path, jpg_path):
    """Convert PNG to JPG for FPDF compatibility"""
    try:
        img = Image.open(png_path)
        rgb_img = img.convert('RGB')
        rgb_img.save(jpg_path, 'JPEG', quality=90)
        return True
    except Exception as e:
        print(f"Image conversion error: {e}")
        return False


# Create PDF
pdf = CompactGuidePDF()
pdf.set_auto_page_break(auto=True, margin=12)
script_dir = os.path.dirname(os.path.abspath(__file__))

# Convert images to JPG
img_files = {
    'app': ('img_app_ui.png', 'img_app_ui.jpg'),
    'excel': ('img_excel.png', 'img_excel.jpg'),
    'qr': ('img_qr.png', 'img_qr.jpg'),
}

for key, (png, jpg) in img_files.items():
    png_path = os.path.join(script_dir, png)
    jpg_path = os.path.join(script_dir, jpg)
    if os.path.exists(png_path):
        convert_to_jpg(png_path, jpg_path)

# ==================== PAGE 1 ====================
pdf.add_page()

# Title
pdf.set_font('Arial', 'B', 22)
pdf.set_text_color(37, 211, 102)
pdf.cell(0, 10, 'WhatsApp Bulk Sender', 0, 1, 'C')
pdf.set_font('Arial', 'I', 11)
pdf.set_text_color(100, 100, 100)
pdf.cell(0, 5, 'Complete User Guide - Send bulk WhatsApp messages easily!', 0, 1, 'C')
pdf.ln(3)

# App Screenshot
img_app = os.path.join(script_dir, 'img_app_ui.jpg')
if os.path.exists(img_app):
    pdf.image(img_app, x=15, w=180)
pdf.ln(3)

# Quick Overview
pdf.green_header('APPLICATION OVERVIEW')
pdf.text_small('This app lets you send personalized WhatsApp messages to multiple contacts from an Excel file. The interface has 3 main columns:')
pdf.ln(1)

# Three columns explanation
pdf.set_font('Arial', 'B', 9)
col_w = 63
pdf.cell(col_w, 4, 'LEFT COLUMN', 0, 0)
pdf.cell(col_w, 4, 'MIDDLE COLUMN', 0, 0)
pdf.cell(col_w, 4, 'RIGHT COLUMN', 0, 1)
pdf.set_font('Arial', '', 8)
pdf.set_text_color(80, 80, 80)
pdf.cell(col_w, 4, '1. Upload Excel file', 0, 0)
pdf.cell(col_w, 4, 'View all contacts from Excel', 0, 0)
pdf.cell(col_w, 4, '3. Connect WhatsApp', 0, 1)
pdf.cell(col_w, 4, '2. Write message template', 0, 0)
pdf.cell(col_w, 4, 'Track sent/pending status', 0, 0)
pdf.cell(col_w, 4, '4. Start/Stop sending', 0, 1)
pdf.cell(col_w, 4, '   (use {{variables}})', 0, 0)
pdf.cell(col_w, 4, '', 0, 0)
pdf.cell(col_w, 4, 'View live status log', 0, 1)
pdf.ln(3)

# Step by Step
pdf.green_header('STEP-BY-STEP GUIDE')

pdf.mini_header('STEP 1: Upload Your Excel File')
pdf.text_small('Click the upload area in the top-left corner. Select your .xlsx, .xls, or .csv file. The app will show total contacts, pending count, and already-sent count. All contacts appear in the middle table.')
pdf.ln(1)

pdf.mini_header('STEP 2: Write Your Message Template')
pdf.text_small('Type your message in the template box. Use {{column_name}} to insert personalized data from Excel. Example:')
pdf.set_font('Courier', '', 8)
pdf.set_fill_color(240, 240, 240)
pdf.multi_cell(0, 4, '  Hi {{name}}, your order {{order_id}} is ready! Thanks, Team', fill=True)
pdf.set_font('Arial', '', 9)
pdf.ln(1)
pdf.tip('Variable names must match Excel column headers exactly!')
pdf.ln(1)

pdf.mini_header('STEP 3: Connect to WhatsApp')
pdf.text_small('Click "Connect WhatsApp" button. Chrome browser opens WhatsApp Web. Scan the QR code with your phone (WhatsApp > Settings > Linked Devices > Link a Device). Wait for green "Connected" status.')
pdf.ln(1)
pdf.tip('Your session is saved! Next time it auto-connects without QR scan.')
pdf.ln(1)

pdf.mini_header('STEP 4: Start Sending Messages')
pdf.text_small('Click "Start Sending" (green button). Watch progress bar and status log. Each message has 5-second delay to prevent WhatsApp ban. Click "Stop" (red) to pause anytime. Excel file auto-updates with "sent" status.')
pdf.warn('Never speed up the delay - WhatsApp may block your account!')


# ==================== PAGE 2 ====================
pdf.add_page()

# Excel Format Section with image
pdf.green_header('EXCEL FILE FORMAT')

# Image
img_excel = os.path.join(script_dir, 'img_excel.jpg')
if os.path.exists(img_excel):
    pdf.image(img_excel, x=15, w=100)
pdf.ln(2)

pdf.mini_header('Required Columns:')
pdf.bullet_small('Phone - Contact number (10 digits or with country code like 919876543210)')
pdf.bullet_small('Name - Contact name (optional but recommended for personalization)')
pdf.bullet_small('Status - Leave empty! App fills this with "sent" after messaging')
pdf.ln(1)

pdf.mini_header('Custom Columns (Optional):')
pdf.text_small('Add any columns you need (Order_ID, Amount, Date, etc.) and use them as {{variables}} in your template. All column names become available as variables automatically!')
pdf.ln(2)

# QR Connection with image
pdf.green_header('CONNECTING WHATSAPP')

img_qr = os.path.join(script_dir, 'img_qr.jpg')
if os.path.exists(img_qr):
    pdf.image(img_qr, x=50, w=100)
pdf.ln(2)

pdf.set_font('Arial', '', 9)
pdf.text_small('1. Click "Connect WhatsApp" in the app')
pdf.text_small('2. Chrome browser opens automatically')
pdf.text_small('3. Open WhatsApp on your phone')
pdf.text_small('4. Go to: Settings > Linked Devices > Link a Device')
pdf.text_small('5. Point camera at QR code on screen')
pdf.text_small('6. Wait for "Connected" (green) status in app')
pdf.ln(2)

# UI Elements Explained
pdf.green_header('UNDERSTANDING THE INTERFACE')

pdf.mini_header('Header Bar (Top)')
pdf.bullet_small('App title with WhatsApp icon')
pdf.bullet_small('Connection status: RED dot = Not connected | GREEN dot = Connected')

pdf.mini_header('Contacts Table (Middle Column)')
pdf.bullet_small('Shows # (row number), Name, Phone, Status for all Excel contacts')
pdf.bullet_small('Status colors: Orange "Pending" = Not sent | Green "Sent" = OK | Red "Failed" = Error')
pdf.bullet_small('Scroll with mouse wheel to see all contacts')

pdf.mini_header('Progress Section (Right Column)')
pdf.bullet_small('Progress bar fills as messages are sent')
pdf.bullet_small('Shows "X / Y messages sent" count')
pdf.bullet_small('Stats update: Pending decreases, Sent increases')

pdf.mini_header('Status Log (Bottom Right)')
pdf.bullet_small('Live feed of all actions with timestamps')
pdf.bullet_small('Shows: file loaded, messages sending, success/fail, wait timers')
pdf.bullet_small('Click "Clear" button to reset the log')


# ==================== PAGE 3 ====================
pdf.add_page()

pdf.green_header('ALL BUTTONS EXPLAINED')

buttons = [
    ('Upload Area (Top Left)', 'Click to open file browser and select Excel/CSV file'),
    ('Connect WhatsApp', 'Opens Chrome browser with WhatsApp Web for QR login'),
    ('Start Sending', 'Begins sending messages to all pending contacts'),
    ('Stop', 'Pauses sending (current message completes first)'),
    ('Clear (in Log)', 'Clears all messages from the status log'),
]
for btn, desc in buttons:
    pdf.set_font('Arial', 'B', 9)
    pdf.set_text_color(37, 211, 102)
    pdf.cell(50, 4, btn, 0, 0)
    pdf.set_font('Arial', '', 9)
    pdf.set_text_color(60, 60, 60)
    pdf.cell(0, 4, desc, 0, 1)
pdf.ln(3)

pdf.green_header('STATUS INDICATORS')
indicators = [
    ('Red Dot (Header)', 'Not connected - click Connect'),
    ('Green Dot (Header)', 'Connected and ready'),
    ('Orange "Pending"', 'Not yet sent'),
    ('Green "Sent"', 'Successfully delivered'),
    ('Red "Failed"', 'Could not send'),
    ('Green "Sending..."', 'Currently sending'),
]
for ind, desc in indicators:
    pdf.set_font('Arial', 'B', 9)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(45, 4, ind, 0, 0)
    pdf.set_font('Arial', '', 9)
    pdf.set_text_color(60, 60, 60)
    pdf.cell(0, 4, desc, 0, 1)
pdf.ln(3)

pdf.green_header('TROUBLESHOOTING')
problems = [
    ('Chrome not opening', 'Install Chrome. Run as Administrator.'),
    ('QR not scanning', 'Phone needs internet. Close Chrome, retry.'),
    ('Messages failing', 'Check phone format. Ensure contact has WhatsApp.'),
    ('App stuck', 'Delete "chrome_profile" folder, restart.'),
    ('Excel not loading', 'Close Excel first.'),
    ('Variables not working', 'Match {{name}} to column header exactly.'),
    ('Account warning', 'Wait 24hrs if blocked. Never speed up delay.'),
    ('"Invalid number"', 'Add country code (91 for India).'),
]
for prob, sol in problems:
    pdf.set_font('Arial', 'B', 8)
    pdf.set_text_color(180, 50, 50)
    pdf.cell(40, 4, prob, 0, 0)
    pdf.set_font('Arial', '', 8)
    pdf.set_text_color(0, 100, 0)
    pdf.cell(0, 4, sol, 0, 1)
pdf.ln(3)

pdf.green_header('QUICK START CHECKLIST')
pdf.set_font('Arial', '', 9)
checklist = [
    '[x] Python 3.8+ installed (check "Add to PATH")',
    '[x] Google Chrome installed (latest version)',
    '[x] Double-click start.bat to launch',
    '[x] Upload Excel with Phone & Name columns',
    '[x] Write message template with {{variables}}',
    '[x] Click Connect WhatsApp & scan QR',
    '[x] Click Start Sending & monitor log',
]
for item in checklist:
    pdf.cell(0, 4, f' {item}', 0, 1)

pdf.ln(3)
pdf.set_font('Arial', 'B', 11)
pdf.set_text_color(37, 211, 102)
pdf.cell(0, 6, 'You are ready to use WhatsApp Bulk Sender!', 0, 1, 'C')
pdf.set_font('Arial', 'I', 9)
pdf.set_text_color(100, 100, 100)
pdf.cell(0, 5, 'For more help, see README.md in the project folder.', 0, 1, 'C')

# Save
output_path = os.path.join(script_dir, 'User_Guide.pdf')
pdf.output(output_path)
print(f"Compact 3-page User Guide created: {output_path}")
