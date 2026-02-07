# WhatsApp Bulk Message Sender

A Python desktop application to send bulk WhatsApp messages using an Excel file for contacts and customizable message templates.

## Features

- 📊 **Excel Import** - Upload .xlsx, .xls, or .csv files with contacts
- 📱 **WhatsApp Web** - Opens Chrome browser for WhatsApp login (scan QR once)
- 📝 **Template Variables** - Use `{{name}}`, `{{phone}}`, etc. from your Excel columns
- ✅ **Auto Status Update** - Excel is updated with "sent" status after each message
- ⏭️ **Skip Sent** - Won't re-send to contacts with "sent" status
- 💾 **Session Persistence** - Stay logged in between app restarts

## Requirements

- Python 3.8 or higher
- Chrome browser installed

## Quick Start

### Option 1: Double-click start.bat
Just double-click `start.bat` - it will setup everything automatically.

### Option 2: Manual Setup
```bash
# Open terminal in the project folder
cd "f:\Work\whatsapp messages automation"

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
# source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

## How to Use

1. **Upload Excel** - Click to select your Excel file
2. **Connect WhatsApp** - Click Connect, scan QR code in browser
3. **Write Template** - Enter your message with `{{variables}}`
4. **Send** - Click Start Sending

## Excel Format

Your Excel file should have these columns:
- **Name** - Contact name (optional but recommended)
- **Phone** - Phone number (with or without country code)
- **Status** - Leave empty, will be set to "sent" after messaging

| Name | Phone | Status |
|------|-------|--------|
| John | 9876543210 | |
| Jane | 8765432109 | |
| Bob | 7654321098 | sent |

## Template Variables

Use `{{column_name}}` to insert data:
```
Hi {{name}},

Your order {{order_id}} is ready for pickup.

Thanks!
```

## Troubleshooting

**Chrome doesn't open?**
- Make sure Chrome is installed
- Try running as administrator

**QR code already scanned but not connecting?**
- Delete the `whatsapp_session` folder and try again

**Messages not sending?**
- Verify phone numbers have correct format
- Add delays if sending fails (WhatsApp rate limiting)
