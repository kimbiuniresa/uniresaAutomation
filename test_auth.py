#!/usr/bin/env python3
"""
Quick Zoho Authentication Test
Run this after generating your App Password
"""

import smtplib
import getpass

def test_zoho_auth():
    """Test Zoho authentication with user input"""
    
    email = "darlington.njikimbi@uniresa.com"
    print(f"Testing authentication for: {email}")
    print("=" * 50)
    
    # Get password from user
    print("\nEnter your Zoho App Password (from Zoho Accounts > Security > App Passwords):")
    password = getpass.getpass("App Password: ")
    
    if not password:
        print("❌ No password entered")
        return
    
    # Test connection
    try:
        print(f"\n🔍 Testing smtppro.zoho.com:587...")
        server = smtplib.SMTP('smtppro.zoho.com', 587)
        server.starttls()
        
        print(f"✅ Connected successfully")
        print(f"🔐 Testing authentication...")
        
        server.login(email, password)
        print(f"🎉 SUCCESS! Authentication worked!")
        print(f"✅ Use this password in your .env file")
        
        server.quit()
        return True
        
    except smtplib.SMTPAuthenticationError as e:
        print(f"❌ Authentication failed: {e}")
        print(f"💡 Make sure you generated an App Password (not your regular password)")
        return False
    except Exception as e:
        print(f"❌ Connection error: {e}")
        return False

if __name__ == "__main__":
    test_zoho_auth()
