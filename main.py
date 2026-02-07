"""
WhatsApp Bulk Message Sender
Python Desktop Application with CustomTkinter UI
"""

import customtkinter as ctk
from tkinter import filedialog, messagebox
import threading
import os
import sys
import time

# Import our modules
from modules.excel_handler import ExcelHandler
from modules.whatsapp_bot import WhatsAppBot
from modules.message_engine import MessageEngine

# Set appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


class WhatsAppBulkSender(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window setup
        self.title("WhatsApp Bulk Sender")
        self.geometry("1200x800")
        self.minsize(1000, 700)
        
        # Colors - Modern flat design (no glassmorphism)
        self.colors = {
            "bg_dark": "#1a1a2e",
            "bg_card": "#16213e",
            "bg_input": "#0f3460",
            "accent": "#25D366",  # WhatsApp green
            "accent_hover": "#128C7E",
            "text": "#ffffff",
            "text_muted": "#a0a0a0",
            "success": "#00c853",
            "warning": "#ffab00",
            "error": "#ff5252",
        }
        
        self.configure(fg_color=self.colors["bg_dark"])
        
        # State
        self.excel_handler = None
        self.whatsapp_bot = None
        self.message_engine = MessageEngine()
        self.contacts = []
        self.is_sending = False
        self.current_file_path = None
        
        # Build UI
        self._create_ui()
        
    def _create_ui(self):
        """Create the main UI layout"""
        # Main container with padding
        self.main_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Header
        self._create_header()
        
        # Content area - 3 columns
        self.content_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.content_frame.pack(fill="both", expand=True, pady=(20, 0))
        self.content_frame.grid_columnconfigure(0, weight=1)
        self.content_frame.grid_columnconfigure(1, weight=1)
        self.content_frame.grid_columnconfigure(2, weight=1)
        self.content_frame.grid_rowconfigure(0, weight=1)
        
        # Left column
        self.left_column = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        self.left_column.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        
        # Middle column - Contacts Table
        self.middle_column = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        self.middle_column.grid(row=0, column=1, sticky="nsew", padx=10)
        
        # Right column
        self.right_column = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        self.right_column.grid(row=0, column=2, sticky="nsew", padx=(10, 0))
        
        # Create sections
        self._create_file_section()
        self._create_template_section()
        self._create_contacts_section()  # NEW: Contacts table
        self._create_whatsapp_section()
        self._create_progress_section()
        self._create_log_section()
        
    def _create_header(self):
        """Create header with title and status"""
        header = ctk.CTkFrame(self.main_frame, fg_color=self.colors["bg_card"], 
                              corner_radius=12, height=70)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        # Logo and title
        title_frame = ctk.CTkFrame(header, fg_color="transparent")
        title_frame.pack(side="left", padx=20, pady=15)
        
        # WhatsApp icon
        icon_label = ctk.CTkLabel(title_frame, text="📱", font=("Segoe UI Emoji", 28))
        icon_label.pack(side="left", padx=(0, 12))
        
        title = ctk.CTkLabel(title_frame, text="WhatsApp Bulk Sender", 
                             font=("Segoe UI", 22, "bold"),
                             text_color=self.colors["accent"])
        title.pack(side="left")
        
        # Status indicator
        self.status_frame = ctk.CTkFrame(header, fg_color=self.colors["bg_input"], 
                                         corner_radius=20)
        self.status_frame.pack(side="right", padx=20, pady=15)
        
        self.status_dot = ctk.CTkLabel(self.status_frame, text="●", 
                                        font=("Segoe UI", 12),
                                        text_color=self.colors["error"])
        self.status_dot.pack(side="left", padx=(12, 6))
        
        self.status_text = ctk.CTkLabel(self.status_frame, text="Not Connected",
                                         font=("Segoe UI", 12),
                                         text_color=self.colors["text_muted"])
        self.status_text.pack(side="left", padx=(0, 12), pady=8)
        
    def _create_file_section(self):
        """Create Excel file upload section"""
        section = ctk.CTkFrame(self.left_column, fg_color=self.colors["bg_card"], 
                               corner_radius=12)
        section.pack(fill="x", pady=(0, 15))
        
        # Section header
        header = ctk.CTkFrame(section, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(15, 10))
        
        step_badge = ctk.CTkLabel(header, text="1", font=("Segoe UI", 12, "bold"),
                                  fg_color=self.colors["accent"], corner_radius=12,
                                  width=24, height=24, text_color="white")
        step_badge.pack(side="left")
        
        ctk.CTkLabel(header, text="Upload Excel File", 
                     font=("Segoe UI", 14, "bold")).pack(side="left", padx=10)
        
        # Upload area
        upload_frame = ctk.CTkFrame(section, fg_color=self.colors["bg_input"],
                                    corner_radius=8, height=80)
        upload_frame.pack(fill="x", padx=20, pady=(0, 15))
        upload_frame.pack_propagate(False)
        
        upload_content = ctk.CTkFrame(upload_frame, fg_color="transparent")
        upload_content.place(relx=0.5, rely=0.5, anchor="center")
        
        self.file_label = ctk.CTkLabel(upload_content, text="📂 Click to select Excel file",
                                       font=("Segoe UI", 13),
                                       text_color=self.colors["text_muted"])
        self.file_label.pack()
        
        ctk.CTkLabel(upload_content, text="Supports: .xlsx, .xls, .csv",
                     font=("Segoe UI", 11),
                     text_color=self.colors["text_muted"]).pack(pady=(5, 0))
        
        # Make clickable
        upload_frame.bind("<Button-1>", lambda e: self._select_file())
        upload_content.bind("<Button-1>", lambda e: self._select_file())
        self.file_label.bind("<Button-1>", lambda e: self._select_file())
        
        # Stats
        self.stats_frame = ctk.CTkFrame(section, fg_color="transparent")
        self.stats_frame.pack(fill="x", padx=20, pady=(0, 15))
        
        self.total_label = ctk.CTkLabel(self.stats_frame, text="Total: 0",
                                        font=("Segoe UI", 12),
                                        text_color=self.colors["text_muted"])
        self.total_label.pack(side="left")
        
        self.pending_label = ctk.CTkLabel(self.stats_frame, text="Pending: 0",
                                          font=("Segoe UI", 12),
                                          text_color=self.colors["warning"])
        self.pending_label.pack(side="left", padx=20)
        
        self.sent_label = ctk.CTkLabel(self.stats_frame, text="Sent: 0",
                                       font=("Segoe UI", 12),
                                       text_color=self.colors["success"])
        self.sent_label.pack(side="left")
        
    def _create_template_section(self):
        """Create message template section"""
        section = ctk.CTkFrame(self.left_column, fg_color=self.colors["bg_card"],
                               corner_radius=12)
        section.pack(fill="both", expand=True)
        
        # Section header
        header = ctk.CTkFrame(section, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(15, 10))
        
        step_badge = ctk.CTkLabel(header, text="2", font=("Segoe UI", 12, "bold"),
                                  fg_color=self.colors["accent"], corner_radius=12,
                                  width=24, height=24, text_color="white")
        step_badge.pack(side="left")
        
        ctk.CTkLabel(header, text="Message Template", 
                     font=("Segoe UI", 14, "bold")).pack(side="left", padx=10)
        
        # Template input
        self.template_input = ctk.CTkTextbox(section, fg_color=self.colors["bg_input"],
                                             font=("Segoe UI", 12), corner_radius=8,
                                             height=150)
        self.template_input.pack(fill="both", expand=True, padx=20, pady=(0, 10))
        self.template_input.insert("1.0", "Hi {{name}},\n\nThis is a message from our company.\n\nBest regards")
        
        # Variables hint
        self.vars_label = ctk.CTkLabel(section, 
                                       text="💡 Use {{column_name}} for variables from Excel",
                                       font=("Segoe UI", 11),
                                       text_color=self.colors["text_muted"],
                                       wraplength=300)
        self.vars_label.pack(padx=20, pady=(0, 15), anchor="w")
        
    def _create_contacts_section(self):
        """Create contacts table section - Shows all contacts from Excel"""
        section = ctk.CTkFrame(self.middle_column, fg_color=self.colors["bg_card"],
                               corner_radius=12)
        section.pack(fill="both", expand=True)
        
        # Section header
        header = ctk.CTkFrame(section, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(15, 10))
        
        ctk.CTkLabel(header, text="📋 Contacts List", 
                     font=("Segoe UI", 14, "bold")).pack(side="left")
        
        self.contacts_count_label = ctk.CTkLabel(header, text="(0 contacts)",
                                                  font=("Segoe UI", 12),
                                                  text_color=self.colors["text_muted"])
        self.contacts_count_label.pack(side="left", padx=10)
        
        # Scrollable contacts frame
        self.contacts_scroll = ctk.CTkScrollableFrame(section, fg_color=self.colors["bg_input"],
                                                       corner_radius=8)
        self.contacts_scroll.pack(fill="both", expand=True, padx=20, pady=(0, 15))
        
        # Table header
        self.table_header = ctk.CTkFrame(self.contacts_scroll, fg_color="transparent")
        self.table_header.pack(fill="x", pady=(5, 10))
        
        ctk.CTkLabel(self.table_header, text="#", font=("Segoe UI", 11, "bold"),
                     text_color=self.colors["text_muted"], width=40).pack(side="left")
        ctk.CTkLabel(self.table_header, text="Name", font=("Segoe UI", 11, "bold"),
                     text_color=self.colors["text_muted"], width=120, anchor="w").pack(side="left", padx=5)
        ctk.CTkLabel(self.table_header, text="Phone", font=("Segoe UI", 11, "bold"),
                     text_color=self.colors["text_muted"], width=120, anchor="w").pack(side="left", padx=5)
        ctk.CTkLabel(self.table_header, text="Status", font=("Segoe UI", 11, "bold"),
                     text_color=self.colors["text_muted"], width=80).pack(side="left", padx=5)
        
        # Placeholder
        self.no_contacts_label = ctk.CTkLabel(self.contacts_scroll, 
                                              text="Upload an Excel file to see contacts",
                                              font=("Segoe UI", 12),
                                              text_color=self.colors["text_muted"])
        self.no_contacts_label.pack(pady=50)
        
        # Store contact row widgets
        self.contact_rows = []
        
    def _create_whatsapp_section(self):
        """Create WhatsApp connection section"""
        section = ctk.CTkFrame(self.right_column, fg_color=self.colors["bg_card"],
                               corner_radius=12)
        section.pack(fill="x", pady=(0, 15))
        
        # Section header
        header = ctk.CTkFrame(section, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(15, 10))
        
        step_badge = ctk.CTkLabel(header, text="3", font=("Segoe UI", 12, "bold"),
                                  fg_color=self.colors["accent"], corner_radius=12,
                                  width=24, height=24, text_color="white")
        step_badge.pack(side="left")
        
        ctk.CTkLabel(header, text="WhatsApp Connection", 
                     font=("Segoe UI", 14, "bold")).pack(side="left", padx=10)
        
        # QR/Status area
        self.qr_frame = ctk.CTkFrame(section, fg_color=self.colors["bg_input"],
                                     corner_radius=8, height=120)
        self.qr_frame.pack(fill="x", padx=20, pady=(0, 15))
        self.qr_frame.pack_propagate(False)
        
        self.qr_content = ctk.CTkFrame(self.qr_frame, fg_color="transparent")
        self.qr_content.place(relx=0.5, rely=0.5, anchor="center")
        
        self.qr_label = ctk.CTkLabel(self.qr_content, text="Click 'Connect' to start",
                                     font=("Segoe UI", 13),
                                     text_color=self.colors["text_muted"])
        self.qr_label.pack()
        
        # Connect button
        self.connect_btn = ctk.CTkButton(section, text="🔗 Connect WhatsApp",
                                         font=("Segoe UI", 13, "bold"),
                                         fg_color=self.colors["accent"],
                                         hover_color=self.colors["accent_hover"],
                                         corner_radius=8, height=40,
                                         command=self._connect_whatsapp)
        self.connect_btn.pack(fill="x", padx=20, pady=(0, 15))
        
    def _create_progress_section(self):
        """Create send controls and progress section"""
        section = ctk.CTkFrame(self.right_column, fg_color=self.colors["bg_card"],
                               corner_radius=12)
        section.pack(fill="x", pady=(0, 15))
        
        # Section header
        header = ctk.CTkFrame(section, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(15, 10))
        
        step_badge = ctk.CTkLabel(header, text="4", font=("Segoe UI", 12, "bold"),
                                  fg_color=self.colors["accent"], corner_radius=12,
                                  width=24, height=24, text_color="white")
        step_badge.pack(side="left")
        
        ctk.CTkLabel(header, text="Send Messages", 
                     font=("Segoe UI", 14, "bold")).pack(side="left", padx=10)
        
        # Buttons
        btn_frame = ctk.CTkFrame(section, fg_color="transparent")
        btn_frame.pack(fill="x", padx=20, pady=(0, 10))
        
        self.send_btn = ctk.CTkButton(btn_frame, text="▶ Start Sending",
                                      font=("Segoe UI", 13, "bold"),
                                      fg_color=self.colors["accent"],
                                      hover_color=self.colors["accent_hover"],
                                      corner_radius=8, height=40,
                                      command=self._start_sending)
        self.send_btn.pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        self.stop_btn = ctk.CTkButton(btn_frame, text="⬛ Stop",
                                      font=("Segoe UI", 13, "bold"),
                                      fg_color=self.colors["error"],
                                      hover_color="#d32f2f",
                                      corner_radius=8, height=40, width=100,
                                      command=self._stop_sending,
                                      state="disabled")
        self.stop_btn.pack(side="left", padx=(5, 0))
        
        # Progress bar
        self.progress_bar = ctk.CTkProgressBar(section, fg_color=self.colors["bg_input"],
                                               progress_color=self.colors["accent"],
                                               corner_radius=4, height=8)
        self.progress_bar.pack(fill="x", padx=20, pady=(10, 5))
        self.progress_bar.set(0)
        
        # Progress text
        self.progress_text = ctk.CTkLabel(section, text="0 / 0 messages sent",
                                          font=("Segoe UI", 12),
                                          text_color=self.colors["text_muted"])
        self.progress_text.pack(padx=20, pady=(0, 15))
        
    def _create_log_section(self):
        """Create status log section"""
        section = ctk.CTkFrame(self.right_column, fg_color=self.colors["bg_card"],
                               corner_radius=12)
        section.pack(fill="both", expand=True)
        
        # Section header
        header = ctk.CTkFrame(section, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(15, 10))
        
        ctk.CTkLabel(header, text="📋 Status Log", 
                     font=("Segoe UI", 14, "bold")).pack(side="left")
        
        # Clear button
        ctk.CTkButton(header, text="Clear", font=("Segoe UI", 11),
                      fg_color="transparent", hover_color=self.colors["bg_input"],
                      text_color=self.colors["text_muted"], width=60, height=28,
                      command=self._clear_log).pack(side="right")
        
        # Log area
        self.log_text = ctk.CTkTextbox(section, fg_color=self.colors["bg_input"],
                                       font=("Consolas", 11), corner_radius=8,
                                       state="disabled")
        self.log_text.pack(fill="both", expand=True, padx=20, pady=(0, 15))
        
        self._log("Application started. Upload an Excel file to begin.")
        
    # =========== Actions ===========
    
    def _select_file(self):
        """Open file dialog to select Excel file"""
        filetypes = [
            ("Excel files", "*.xlsx *.xls"),
            ("CSV files", "*.csv"),
            ("All files", "*.*")
        ]
        filepath = filedialog.askopenfilename(title="Select Excel File",
                                              filetypes=filetypes)
        if filepath:
            self._load_excel(filepath)
            
    def _load_excel(self, filepath):
        """Load and parse Excel file"""
        try:
            self.excel_handler = ExcelHandler(filepath)
            self.contacts = self.excel_handler.get_contacts()
            self.current_file_path = filepath
            
            # Update UI
            filename = os.path.basename(filepath)
            self.file_label.configure(text=f"📄 {filename}", 
                                      text_color=self.colors["accent"])
            
            # Update stats
            total = len(self.contacts)
            pending = len([c for c in self.contacts if not c.get('is_sent', False)])
            sent = total - pending
            
            self.total_label.configure(text=f"Total: {total}")
            self.pending_label.configure(text=f"Pending: {pending}")
            self.sent_label.configure(text=f"Sent: {sent}")
            
            # Update variables hint
            columns = self.excel_handler.get_columns()
            vars_text = ", ".join([f"{{{{{c}}}}}" for c in columns[:5]])
            if len(columns) > 5:
                vars_text += f" ... (+{len(columns)-5} more)"
            self.vars_label.configure(text=f"💡 Variables: {vars_text}")
            
            # Update contacts table
            self._update_contacts_table()
            
            self._log(f"✓ Loaded {total} contacts ({pending} pending)")
            
        except Exception as e:
            self._log(f"✗ Error loading file: {str(e)}", "error")
            messagebox.showerror("Error", f"Failed to load file:\n{str(e)}")
            
    def _update_contacts_table(self):
        """Update the contacts table with current contacts"""
        # Clear existing rows
        for row in self.contact_rows:
            row.destroy()
        self.contact_rows = []
        
        # Hide placeholder
        self.no_contacts_label.pack_forget()
        
        # Update count
        self.contacts_count_label.configure(text=f"({len(self.contacts)} contacts)")
        
        # Add contact rows
        for i, contact in enumerate(self.contacts):
            row = ctk.CTkFrame(self.contacts_scroll, fg_color="transparent", height=30)
            row.pack(fill="x", pady=2)
            row.pack_propagate(False)
            
            # Row number
            ctk.CTkLabel(row, text=str(i + 1), font=("Segoe UI", 11),
                        text_color=self.colors["text_muted"], width=40).pack(side="left")
            
            # Name
            name = contact.get('name', '-')[:15]  # Truncate long names
            ctk.CTkLabel(row, text=name, font=("Segoe UI", 11),
                        text_color=self.colors["text"], width=120, anchor="w").pack(side="left", padx=5)
            
            # Phone
            phone = contact.get('phone', '-')
            if len(phone) > 12:
                phone = phone[:12] + "..."
            ctk.CTkLabel(row, text=phone, font=("Segoe UI", 11),
                        text_color=self.colors["text_muted"], width=120, anchor="w").pack(side="left", padx=5)
            
            # Status
            is_sent = contact.get('is_sent', False)
            status_text = "✓ Sent" if is_sent else "Pending"
            status_color = self.colors["success"] if is_sent else self.colors["warning"]
            status_label = ctk.CTkLabel(row, text=status_text, font=("Segoe UI", 11),
                                        text_color=status_color, width=80)
            status_label.pack(side="left", padx=5)
            
            # Store reference for later updates
            contact['_status_label'] = status_label
            
            self.contact_rows.append(row)
            
    def _update_contact_status(self, index, status):
        """Update a single contact's status in the table"""
        if index < len(self.contacts):
            contact = self.contacts[index]
            if '_status_label' in contact:
                if status == 'sent':
                    contact['_status_label'].configure(text="✓ Sent", 
                                                       text_color=self.colors["success"])
                elif status == 'failed':
                    contact['_status_label'].configure(text="✗ Failed",
                                                       text_color=self.colors["error"])
                elif status == 'sending':
                    contact['_status_label'].configure(text="⏳ Sending...",
                                                       text_color=self.colors["accent"])
            
    def _connect_whatsapp(self):
        """Connect to WhatsApp Web"""
        self.connect_btn.configure(state="disabled", text="Connecting...")
        self.qr_label.configure(text="Opening WhatsApp Web...")
        self._log("Starting WhatsApp Web connection...")
        
        # Run in background thread
        thread = threading.Thread(target=self._do_connect, daemon=True)
        thread.start()
        
    def _do_connect(self):
        """Background thread for WhatsApp connection"""
        try:
            self.whatsapp_bot = WhatsAppBot(
                on_qr=self._on_qr_update,
                on_ready=self._on_whatsapp_ready,
                on_error=self._on_whatsapp_error
            )
            self.whatsapp_bot.start()
        except Exception as e:
            self.after(0, lambda: self._on_whatsapp_error(str(e)))
            
    def _on_qr_update(self, message):
        """Called when QR status updates"""
        self.after(0, lambda: self.qr_label.configure(text=message))
        
    def _on_whatsapp_ready(self):
        """Called when WhatsApp is connected"""
        self.after(0, self._update_connected_state)
        
    def _update_connected_state(self):
        """Update UI for connected state"""
        self.status_dot.configure(text_color=self.colors["success"])
        self.status_text.configure(text="Connected", text_color=self.colors["success"])
        self.qr_label.configure(text="✓ WhatsApp Connected!", 
                                text_color=self.colors["success"])
        self.connect_btn.configure(state="normal", text="✓ Connected",
                                   fg_color=self.colors["success"])
        self._log("✓ WhatsApp Web connected successfully!")
        
    def _on_whatsapp_error(self, error):
        """Called on WhatsApp connection error"""
        self.after(0, lambda: self._handle_whatsapp_error(error))
        
    def _handle_whatsapp_error(self, error):
        self.status_dot.configure(text_color=self.colors["error"])
        self.status_text.configure(text="Error", text_color=self.colors["error"])
        self.qr_label.configure(text=f"Error: {error}", text_color=self.colors["error"])
        self.connect_btn.configure(state="normal", text="🔗 Retry Connection")
        self._log(f"✗ Connection error: {error}", "error")
        
    def _start_sending(self):
        """Start sending messages"""
        if not self.contacts:
            messagebox.showwarning("Warning", "Please upload an Excel file first.")
            return
            
        if not self.whatsapp_bot or not self.whatsapp_bot.is_ready:
            messagebox.showwarning("Warning", "Please connect to WhatsApp first.")
            return
            
        template = self.template_input.get("1.0", "end-1c")
        if not template.strip():
            messagebox.showwarning("Warning", "Please enter a message template.")
            return
            
        # Check pending count
        pending = [c for c in self.contacts if not c.get('is_sent', False)]
        if len(pending) == 0:
            messagebox.showinfo("Info", "All contacts have already been sent messages.")
            return
            
        self.is_sending = True
        self.send_btn.configure(state="disabled")
        self.stop_btn.configure(state="normal")
        
        self._log(f"Starting to send {len(pending)} messages...")
        
        # Start sending in background
        thread = threading.Thread(target=self._do_send, args=(template,), daemon=True)
        thread.start()
        
    def _do_send(self, template):
        """Background thread for sending messages"""
        pending_indices = [(i, c) for i, c in enumerate(self.contacts) if not c.get('is_sent', False)]
        total = len(pending_indices)
        sent = 0
        failed = 0
        
        for idx, (contact_index, contact) in enumerate(pending_indices):
            if not self.is_sending:
                self.after(0, lambda: self._log("⚠ Sending stopped by user."))
                break
                
            try:
                # Process template
                message = self.message_engine.process(template, contact)
                phone = contact.get('phone', '')
                name = contact.get('name', phone)
                
                # Update status to sending
                self.after(0, lambda ci=contact_index: self._update_contact_status(ci, 'sending'))
                self.after(0, lambda n=name, p=phone: self._log(f"📤 Sending to {n} ({p})..."))
                
                # Send message
                success = self.whatsapp_bot.send_message(phone, message)
                
                if success:
                    sent += 1
                    contact['is_sent'] = True
                    # Update Excel
                    self.excel_handler.update_status(contact['row_index'], 'sent')
                    # Update table
                    self.after(0, lambda ci=contact_index: self._update_contact_status(ci, 'sent'))
                    self.after(0, lambda n=name: self._log(f"✓ Sent to {n}"))
                else:
                    failed += 1
                    self.after(0, lambda ci=contact_index: self._update_contact_status(ci, 'failed'))
                    self.after(0, lambda n=name: self._log(f"✗ Failed: {n}", "error"))
                    
            except Exception as e:
                failed += 1
                self.after(0, lambda ci=contact_index: self._update_contact_status(ci, 'failed'))
                self.after(0, lambda e=str(e): self._log(f"✗ Error: {e}", "error"))
                
            # Update progress
            progress = (idx + 1) / total
            self.after(0, lambda p=progress, s=sent, t=total: self._update_progress(p, s, t))
            
            # IMPORTANT: Wait between messages to avoid WhatsApp ban
            if idx < total - 1 and self.is_sending:
                wait_time = 5  # 5 seconds between messages
                self.after(0, lambda w=wait_time: self._log(f"⏳ Waiting {w}s before next message..."))
                time.sleep(wait_time)
            
        # Complete
        self.after(0, lambda: self._sending_complete(sent, failed, total))
        
    def _update_progress(self, progress, sent, total):
        """Update progress bar and text"""
        self.progress_bar.set(progress)
        self.progress_text.configure(text=f"{sent} / {total} messages sent")
        
        # Update stats
        pending = len([c for c in self.contacts if not c.get('is_sent', False)])
        sent_total = len(self.contacts) - pending
        self.pending_label.configure(text=f"Pending: {pending}")
        self.sent_label.configure(text=f"Sent: {sent_total}")
        
    def _sending_complete(self, sent, failed, total):
        """Called when sending is complete"""
        self.is_sending = False
        self.send_btn.configure(state="normal")
        self.stop_btn.configure(state="disabled")
        self._log(f"✓ Complete! Sent: {sent}, Failed: {failed}")
        messagebox.showinfo("Complete", 
                           f"Sending complete!\n\nSent: {sent}\nFailed: {failed}\n\nExcel file has been updated.")
        
    def _stop_sending(self):
        """Stop sending messages"""
        self.is_sending = False
        self.stop_btn.configure(state="disabled")
        self._log("⚠ Stopping...")
        
    def _clear_log(self):
        """Clear the log area"""
        self.log_text.configure(state="normal")
        self.log_text.delete("1.0", "end")
        self.log_text.configure(state="disabled")
        
    def _log(self, message, level="info"):
        """Add message to log"""
        import datetime
        time_str = datetime.datetime.now().strftime("%H:%M:%S")
        
        self.log_text.configure(state="normal")
        self.log_text.insert("end", f"[{time_str}] {message}\n")
        self.log_text.see("end")
        self.log_text.configure(state="disabled")
        

if __name__ == "__main__":
    app = WhatsAppBulkSender()
    app.mainloop()
