# Uniresa Automation Suite

A comprehensive Flask-based automation platform for business operations including email campaigns, web scraping, data cleaning, WhatsApp messaging, and more.

## 🚀 Features

### ✅ Currently Available
- **Email Automation**: Send personalized bulk emails to hotels and businesses
- **Dataset Management**: Upload and process CSV datasets
- **Template System**: Customizable email templates
- **Campaign Tracking**: Real-time monitoring of email campaigns
- **Rate Limiting**: Built-in spam prevention

### 🔄 Coming Soon
- Web Scraping (Google Maps, websites)
- WhatsApp Messaging
- Data Cleaning & Processing
- Analytics & Reports
- Scheduled Tasks

## 📁 Project Structure

```
AUTOMATION/
├── app.py                      # Main Flask application
├── config.py                   # Configuration settings
├── requirements.txt            # Python dependencies
├── .env                       # Environment variables
├── templates/
│   ├── index.html             # Homepage
│   ├── email_automation.html  # Email automation interface
│   └── email_template.html    # Email template for hotels
├── sample_data/
│   └── hotels_cameroon.csv    # Sample hotel dataset
└── uploads/                   # Uploaded datasets (auto-created)
```

## 🛠️ Installation & Setup

### 1. Clone or Download the Project
```bash
cd /path/to/your/project
```

### 2. Install Python Dependencies
```bash
# Activate your virtual environment first
source venv/bin/activate

# Then install dependencies
pip install -r requirements.txt
```

### 3. Configure Email Settings
Copy the environment template and configure your credentials:

```bash
cp .env.example .env
```

Then edit the `.env` file with your email credentials:

```env
# Email Configuration
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
EMAIL_USER=your-email@gmail.com
EMAIL_PASSWORD=your-app-password
EMAIL_FROM_NAME=Uniresa Team

# App Configuration
SECRET_KEY=your-secret-key-here
DEBUG=True
```

**Important**: For Gmail, you need to:
1. Enable 2-Factor Authentication
2. Generate an App Password
3. Use the App Password (not your regular password)

### 4. Run the Application
```bash
# Activate virtual environment and run
source venv/bin/activate
python app.py
```

The application will be available at: `http://localhost:5000`

## 📧 Email Automation Setup

### Email Configuration for Gmail
1. Go to your Google Account settings
2. Enable 2-Factor Authentication
3. Generate an App Password:
   - Go to Security → 2-Step Verification → App passwords
   - Select "Mail" and your device
   - Copy the generated 16-character password
4. Update `.env` file with your credentials

### Dataset Requirements
Your CSV file must contain these columns:
- `name`: Hotel/Business name
- `email`: Email address
- `address`: Location (optional)
- `phone`: Phone number (optional)
- `rating`: Rating (optional)

Example CSV format:
```csv
name,email,address,phone,rating
Hotel Example,contact@hotel.com,"City, Country",+237123456789,4.5
```

## 🎯 Usage Guide

### 1. Access the Platform
- Open `http://localhost:5000` in your browser
- Navigate to "Email Automation"

### 2. Upload Dataset
- Click "Choose File" or drag & drop your CSV
- Verify the dataset information displayed
- Ensure required columns are present

### 3. Configure Email Campaign
- Set email subject line
- Adjust delay between emails (recommended: 2-5 seconds)
- Select email template

### 4. Start Campaign
- Click "Start Email Campaign"
- Monitor progress in real-time
- View logs and statistics

### 5. Track Results
- View sent/failed email counts
- Check campaign logs
- Review detailed statistics

## 📝 Email Template Customization

The email template (`templates/email_template.html`) uses these placeholders:
- `{hotel_name}`: Hotel/Business name
- `{hotel_address}`: Address
- `{hotel_rating}`: Rating
- `{hotel_phone}`: Phone number
- `{current_date}`: Current date

You can customize the template to match your branding and messaging.

## ⚡ Features Overview

### Email Automation
- **Bulk Email Sending**: Send to hundreds of contacts
- **Personalization**: Dynamic content based on dataset
- **Rate Limiting**: Prevents spam detection
- **Error Handling**: Robust failure management
- **Progress Tracking**: Real-time campaign monitoring

### Security Features
- **Environment Variables**: Secure credential storage
- **Input Validation**: CSV file validation
- **Error Logging**: Comprehensive logging system
- **Rate Limiting**: Spam prevention

### User Interface
- **Responsive Design**: Works on all devices
- **Real-time Updates**: Live progress tracking
- **File Upload**: Drag & drop support
- **Status Dashboard**: Campaign statistics

## 🔧 Configuration Options

### Email Settings
```python
SMTP_SERVER = 'smtp.gmail.com'      # SMTP server
SMTP_PORT = 587                     # SMTP port
EMAIL_DELAY = 2                     # Seconds between emails
MAX_EMAILS_PER_HOUR = 100          # Rate limit
```

### File Upload
```python
UPLOAD_FOLDER = 'uploads'           # Upload directory
MAX_CONTENT_LENGTH = 16MB           # Max file size
```

## 📊 Sample Data

A sample dataset is included in `sample_data/hotels_cameroon.csv` with 30 hotels from Cameroon. You can use this to test the email automation feature.

## 🚀 Future Enhancements

### Web Scraping Module
- Google Maps scraping
- Website data extraction
- Social media scraping

### WhatsApp Integration
- Bulk WhatsApp messaging
- Template management
- Contact list management

### Data Processing
- Data cleaning algorithms
- Duplicate detection
- Data validation

### Analytics
- Campaign performance metrics
- ROI tracking
- A/B testing

## 🛡️ Best Practices

### Email Campaigns
1. Use appropriate delays (2-5 seconds) between emails
2. Personalize email content
3. Include unsubscribe options
4. Monitor bounce rates
5. Respect email marketing laws

### Data Management
1. Validate CSV files before upload
2. Clean data before campaigns
3. Backup important datasets
4. Monitor file sizes

### Security
1. Use environment variables for credentials
2. Regularly update dependencies
3. Monitor logs for errors
4. Use strong passwords

## 📞 Support

For questions or issues:
- Check the logs in `automation.log`
- Verify your email credentials
- Ensure CSV format is correct
- Check internet connectivity

## 📄 License

This project is proprietary software for Uniresa internal use.

---

**Built with ❤️ for Uniresa's automation needs**
