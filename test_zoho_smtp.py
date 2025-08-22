#!/usr/bin/env python3
"""
Zoho Mail SMTP Test Script
Run this to test your Zoho Mail SMTP settings
"""

import smtplib
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_zoho_smtp():
    """Test Zoho SMTP connection"""
    
    # SMTP configurations to try
    smtp_configs = [
        ('smtp.zoho.com', 587),
        ('smtppro.zoho.com', 587),
        ('smtp.zoho.eu', 587),
        ('smtp.zoho.com', 465),  # SSL port
    ]
    
    email = os.getenv('EMAIL_USER')
    password = os.getenv('EMAIL_PASSWORD')
    
    if not email or not password:
        print("❌ EMAIL_USER or EMAIL_PASSWORD not set in .env file")
        return
    
    print(f"🧪 Testing SMTP connection for: {email}")
    print("=" * 50)
    
    for smtp_server, port in smtp_configs:
        print(f"\n🔍 Testing {smtp_server}:{port}")
        
        try:
            if port == 465:
                # SSL connection
                server = smtplib.SMTP_SSL(smtp_server, port)
            else:
                # STARTTLS connection
                server = smtplib.SMTP(smtp_server, port)
                server.starttls()
            
            print(f"✅ Connected to {smtp_server}:{port}")
            
            # Test login
            server.login(email, password)
            print(f"✅ Authentication successful!")
            
            server.quit()
            print(f"🎉 SUCCESS: Use {smtp_server}:{port}")
            return smtp_server, port
            
        except smtplib.SMTPAuthenticationError as e:
            print(f"❌ Authentication failed: {e}")
        except smtplib.SMTPConnectError as e:
            print(f"❌ Connection failed: {e}")
        except Exception as e:
            print(f"❌ Error: {e}")
    
    print("\n💡 Troubleshooting steps:")
    print("1. Enable IMAP/POP access in Zoho Mail settings")
    print("2. If 2FA is enabled, generate an App Password")
    print("3. Try disabling 2FA temporarily")
    print("4. Check if you're using the correct SMTP server for your account type")

if __name__ == "__main__":
    test_zoho_smtp()
