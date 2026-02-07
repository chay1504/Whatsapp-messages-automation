"""
WhatsApp Bot Module - Focus on message box + Enter key approach
"""

import time
import os
import urllib.parse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException
from webdriver_manager.chrome import ChromeDriverManager


class WhatsAppBot:
    def __init__(self, on_qr=None, on_ready=None, on_error=None):
        self.driver = None
        self.is_ready = False
        self.on_qr = on_qr or (lambda x: None)
        self.on_ready = on_ready or (lambda: None)
        self.on_error = on_error or (lambda x: None)
        self.profile_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'chrome_profile')
        
    def start(self):
        """Start WhatsApp Web in Chrome"""
        try:
            profile_path = os.path.abspath(self.profile_dir)
            os.makedirs(profile_path, exist_ok=True)
            
            options = Options()
            options.add_argument(f'--user-data-dir={profile_path}')
            options.add_argument('--profile-directory=Default')
            options.add_argument('--start-maximized')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_experimental_option('excludeSwitches', ['enable-logging', 'enable-automation'])
            
            self.on_qr("Starting Chrome browser...")
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=options)
            
            self.on_qr("Opening WhatsApp Web...")
            self.driver.get("https://web.whatsapp.com")
            time.sleep(5)
            self._wait_for_login()
            
        except Exception as e:
            self.on_error(str(e))
            
    def _wait_for_login(self):
        """Wait for login"""
        self.on_qr("Checking login...")
        try:
            try:
                WebDriverWait(self.driver, 15).until(
                    EC.presence_of_element_located((By.ID, 'pane-side'))
                )
                self.is_ready = True
                self.on_ready()
                return
            except:
                pass
            
            self.on_qr("Please scan QR code...")
            WebDriverWait(self.driver, 120).until(
                EC.presence_of_element_located((By.ID, 'pane-side'))
            )
            self.is_ready = True
            self.on_ready()
        except Exception as e:
            self.on_error(f"Login error: {str(e)}")
            
    def send_message(self, phone, message):
        """Send message - using message box focus + Enter"""
        if not self.is_ready or not self.driver:
            return False
            
        try:
            # Clean phone
            clean_phone = ''.join(filter(str.isdigit, str(phone)))
            if len(clean_phone) == 10:
                clean_phone = '91' + clean_phone
            
            # Navigate to chat
            encoded_message = urllib.parse.quote(message)
            url = f"https://web.whatsapp.com/send?phone={clean_phone}&text={encoded_message}"
            
            print(f"Opening chat for {clean_phone}...")
            self.driver.get(url)
            
            # Wait for page to load
            time.sleep(10)
            
            # Check for invalid number popup
            try:
                page_text = self.driver.page_source
                if "invalid" in page_text.lower() and "phone number" in page_text.lower():
                    print(f"Invalid number: {clean_phone}")
                    return False
            except:
                pass
            
            # Wait for message input box
            try:
                msg_box = WebDriverWait(self.driver, 15).until(
                    EC.presence_of_element_located((By.XPATH, 
                        '//div[@contenteditable="true"][@data-tab="10"]'))
                )
            except:
                try:
                    msg_box = self.driver.find_element(By.XPATH, '//footer//div[@contenteditable="true"]')
                except:
                    print("Message box not found")
                    return False
            
            # Click on the message box to focus
            try:
                msg_box.click()
                time.sleep(0.5)
            except:
                pass
            
            # Press Enter to send
            try:
                msg_box.send_keys(Keys.ENTER)
                time.sleep(3)
                print(f"✓ Sent to {clean_phone}")
                return True
            except Exception as e:
                print(f"Enter failed: {e}")
            
            # Fallback: Use ActionChains
            try:
                actions = ActionChains(self.driver)
                actions.send_keys(Keys.ENTER)
                actions.perform()
                time.sleep(3)
                print(f"✓ Sent via ActionChains to {clean_phone}")
                return True
            except Exception as e:
                print(f"ActionChains Enter failed: {e}")
            
            return False
                    
        except Exception as e:
            print(f"Error: {e}")
            return False
            
    def close(self):
        if self.driver:
            try:
                self.driver.quit()
            except:
                pass
            self.driver = None
            self.is_ready = False
