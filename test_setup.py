#!/usr/bin/env python3
"""
Test script to verify the Uniresa Automation Suite setup
"""

import os
import pandas as pd
from config import EmailConfig, AppConfig

def test_environment():
    """Test if environment is properly configured"""
    print("🔧 Testing Environment Configuration...")
    
    # Test environment variables
    env_vars = [
        'EMAIL_USER', 'EMAIL_PASSWORD', 'SMTP_SERVER', 'SMTP_PORT'
    ]
    
    missing_vars = []
    for var in env_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Missing environment variables: {', '.join(missing_vars)}")
        print("💡 Please update your .env file with proper email credentials")
    else:
        print("✅ Environment variables configured")
    
    return len(missing_vars) == 0

def test_dataset():
    """Test sample dataset loading"""
    print("\n📊 Testing Dataset Loading...")
    
    dataset_path = 'sample_data/hotels_cameroon.csv'
    
    try:
        df = pd.read_csv(dataset_path)
        print(f"✅ Sample dataset loaded successfully")
        print(f"   - Total hotels: {len(df)}")
        print(f"   - Columns: {', '.join(df.columns)}")
        
        # Check required columns
        required_cols = ['name', 'email']
        missing_cols = [col for col in required_cols if col not in df.columns]
        
        if missing_cols:
            print(f"❌ Missing required columns: {', '.join(missing_cols)}")
            return False
        else:
            print("✅ All required columns present")
            
        # Show sample data
        print("\n📋 Sample entries:")
        for i, row in df.head(3).iterrows():
            print(f"   {i+1}. {row['name']} - {row['email']}")
            
        return True
        
    except FileNotFoundError:
        print(f"❌ Sample dataset not found: {dataset_path}")
        return False
    except Exception as e:
        print(f"❌ Error loading dataset: {str(e)}")
        return False

def test_email_config():
    """Test email configuration"""
    print("\n📧 Testing Email Configuration...")
    
    try:
        config = EmailConfig()
        print(f"✅ Email configuration loaded")
        print(f"   - SMTP Server: {config.SMTP_SERVER}")
        print(f"   - SMTP Port: {config.SMTP_PORT}")
        print(f"   - Email User: {config.EMAIL_USER}")
        print(f"   - Email Delay: {config.EMAIL_DELAY} seconds")
        
        # Don't show password for security
        has_password = bool(config.EMAIL_PASSWORD and config.EMAIL_PASSWORD != 'your-app-password')
        print(f"   - Password Configured: {'✅ Yes' if has_password else '❌ No'}")
        
        return has_password
        
    except Exception as e:
        print(f"❌ Error loading email config: {str(e)}")
        return False

def test_flask_imports():
    """Test Flask and other imports"""
    print("\n🐍 Testing Python Imports...")
    
    try:
        import flask
        import pandas
        import smtplib
        from email.mime.text import MIMEText
        from email.mime.multipart import MIMEMultipart
        
        print("✅ All required packages imported successfully")
        print(f"   - Flask version: {flask.__version__}")
        print(f"   - Pandas version: {pandas.__version__}")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {str(e)}")
        print("💡 Run: pip install -r requirements.txt")
        return False

def test_file_structure():
    """Test if all required files exist"""
    print("\n📁 Testing File Structure...")
    
    required_files = [
        'app.py',
        'config.py',
        'requirements.txt',
        '.env',
        'templates/index.html',
        'templates/email_automation.html',
        'templates/email_template.html',
        'sample_data/hotels_cameroon.csv'
    ]
    
    missing_files = []
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    
    if missing_files:
        print(f"❌ Missing files: {', '.join(missing_files)}")
        return False
    else:
        print("✅ All required files present")
        return True

def main():
    """Run all tests"""
    print("🚀 Uniresa Automation Suite - Setup Test")
    print("=" * 50)
    
    tests = [
        ("File Structure", test_file_structure),
        ("Python Imports", test_flask_imports),
        ("Environment Config", test_environment),
        ("Email Configuration", test_email_config),
        ("Dataset Loading", test_dataset)
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ Error in {test_name}: {str(e)}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 50)
    print("📋 Test Summary:")
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"   {test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n🎯 Results: {passed}/{len(results)} tests passed")
    
    if passed == len(results):
        print("\n🎉 All tests passed! Your automation suite is ready to use.")
        print("💡 Next steps:")
        print("   1. Update .env with your email credentials")
        print("   2. Run: python app.py")
        print("   3. Open: http://localhost:5000")
    else:
        print("\n⚠️  Some tests failed. Please fix the issues above before proceeding.")
        
    return passed == len(results)

if __name__ == "__main__":
    main()
