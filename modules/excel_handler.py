"""
Excel Handler Module
Handles parsing and updating Excel files
"""

import pandas as pd
import os


class ExcelHandler:
    def __init__(self, filepath):
        self.filepath = filepath
        self.df = None
        self.phone_col = None
        self.name_col = None
        self.status_col = None
        self._load()
        
    def _load(self):
        """Load the Excel file"""
        ext = os.path.splitext(self.filepath)[1].lower()
        
        if ext == '.csv':
            self.df = pd.read_csv(self.filepath, dtype=str)
        else:
            self.df = pd.read_excel(self.filepath, dtype=str)
            
        # Fill NaN with empty strings
        self.df = self.df.fillna('')
        
        # Find columns
        self._detect_columns()
        
        # Add status column if not exists
        if self.status_col is None:
            self.df['Status'] = ''
            self.status_col = 'Status'
            
    def _detect_columns(self):
        """Auto-detect phone, name, and status columns"""
        columns = [c.lower() for c in self.df.columns]
        
        # Find phone column
        phone_keywords = ['phone', 'mobile', 'number', 'contact', 'tel', 'cell']
        for i, col in enumerate(columns):
            if any(kw in col for kw in phone_keywords):
                self.phone_col = self.df.columns[i]
                break
                
        # Find name column
        name_keywords = ['name', 'customer', 'client', 'person']
        for i, col in enumerate(columns):
            if any(kw in col for kw in name_keywords):
                self.name_col = self.df.columns[i]
                break
                
        # Find status column
        status_keywords = ['status', 'sent', 'state']
        for i, col in enumerate(columns):
            if any(kw in col for kw in status_keywords):
                self.status_col = self.df.columns[i]
                break
                
        if self.phone_col is None:
            raise ValueError("No phone number column found. Please include 'Phone' or 'Mobile' column.")
            
    def get_columns(self):
        """Get all column names"""
        return list(self.df.columns)
        
    def get_contacts(self):
        """Get list of contacts with all data"""
        contacts = []
        
        for idx, row in self.df.iterrows():
            phone = str(row[self.phone_col]).strip()
            phone = self._normalize_phone(phone)
            
            if not phone or len(phone) < 10:
                continue
                
            contact = {
                'row_index': idx,
                'phone': phone,
                'name': row[self.name_col] if self.name_col else '',
                'is_sent': self._is_sent(row),
            }
            
            # Add all columns as data
            for col in self.df.columns:
                key = col.lower().replace(' ', '_')
                contact[key] = row[col]
                
            contacts.append(contact)
            
        return contacts
        
    def _normalize_phone(self, phone):
        """Normalize phone number format"""
        # Remove common characters
        phone = phone.replace(' ', '').replace('-', '').replace('(', '').replace(')', '')
        phone = phone.replace('+', '').replace('.', '')
        
        # Remove leading zeros if followed by country code
        if phone.startswith('0') and len(phone) == 10:
            phone = '91' + phone[1:]  # Assume India
        elif phone.startswith('0'):
            phone = phone[1:]
            
        # Add country code if not present (10 digits = add 91)
        if len(phone) == 10:
            phone = '91' + phone
            
        return phone
        
    def _is_sent(self, row):
        """Check if message was already sent"""
        if self.status_col is None:
            return False
        status = str(row[self.status_col]).lower().strip()
        return status in ['sent', 'done', 'yes', 'completed', '1', 'true']
        
    def update_status(self, row_index, status):
        """Update status in Excel file"""
        try:
            self.df.at[row_index, self.status_col] = status
            
            # Save back to file
            ext = os.path.splitext(self.filepath)[1].lower()
            if ext == '.csv':
                self.df.to_csv(self.filepath, index=False)
            else:
                self.df.to_excel(self.filepath, index=False)
        except Exception as e:
            print(f"Error updating Excel: {e}")
