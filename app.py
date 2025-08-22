from flask import Flask, render_template, request, jsonify, redirect, url_for
import pandas as pd
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
import time
import logging
from datetime import datetime
from config import EmailConfig

app = Flask(__name__)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('automation.log'),
        logging.StreamHandler()
    ]
)

class EmailAutomation:
    def __init__(self, config):
        self.config = config
        self.sent_emails = []
        self.failed_emails = []
    
    def read_hotel_dataset(self, file_path):
        """Read hotel dataset from CSV file"""
        try:
            df = pd.read_csv(file_path)
            logging.info(f"Successfully loaded {len(df)} hotels from dataset")
            return df
        except Exception as e:
            logging.error(f"Error reading dataset: {str(e)}")
            return None
    
    def prepare_email_content(self, hotel_data, template_path):
        """Prepare personalized email content for each hotel"""
        try:
            with open(template_path, 'r', encoding='utf-8') as file:
                template = file.read()
            
            # Use safe replacement instead of format to avoid CSS conflicts
            content = template.replace('{hotel_name}', str(hotel_data.get('name', 'Dear Hotel Manager')))
            content = content.replace('{hotel_address}', str(hotel_data.get('address', 'Your Location')))
            content = content.replace('{hotel_rating}', str(hotel_data.get('star_count', 'N/A')))  # Changed to star_count
            content = content.replace('{hotel_phone}', str(hotel_data.get('phone', 'N/A')))
            content = content.replace('{current_date}', datetime.now().strftime("%B %d, %Y"))
            
            return content
        except Exception as e:
            logging.error(f"Error preparing email content: {str(e)}")
            return None
    
    def send_email(self, to_email, subject, content, hotel_name):
        """Send individual email"""
        try:
            # Create message
            msg = MIMEMultipart()
            msg['From'] = self.config.EMAIL_USER
            msg['To'] = to_email
            msg['Subject'] = subject
            
            # Add body to email
            msg.attach(MIMEText(content, 'html'))
            
            # Create SMTP session
            logging.info(f"Connecting to SMTP server: {self.config.SMTP_SERVER}:{self.config.SMTP_PORT}")
            server = smtplib.SMTP(self.config.SMTP_SERVER, self.config.SMTP_PORT)
            # server.set_debuglevel(1)  # Disabled debugging for cleaner logs
            
            logging.info("Starting TLS encryption...")
            server.starttls()  # Enable security
            
            logging.info(f"Attempting login with user: {self.config.EMAIL_USER}")
            server.login(self.config.EMAIL_USER, self.config.EMAIL_PASSWORD)
            
            # Send email
            text = msg.as_string()
            server.sendmail(self.config.EMAIL_USER, to_email, text)
            server.quit()
            
            logging.info(f"Email sent successfully to {hotel_name} ({to_email})")
            self.sent_emails.append({
                'hotel_name': hotel_name,
                'email': to_email,
                'timestamp': datetime.now().isoformat(),
                'status': 'success'
            })
            return True
            
        except Exception as e:
            logging.error(f"Failed to send email to {hotel_name} ({to_email}): {str(e)}")
            self.failed_emails.append({
                'hotel_name': hotel_name,
                'email': to_email,
                'timestamp': datetime.now().isoformat(),
                'error': str(e)
            })
            return False
    
    def bulk_send_emails(self, dataset_path, template_path, subject, delay=2):
        """Send bulk emails to all hotels in dataset"""
        df = self.read_hotel_dataset(dataset_path)
        if df is None:
            return False
        
        total_hotels = len(df)
        sent_count = 0
        failed_count = 0
        
        logging.info(f"Starting bulk email campaign to {total_hotels} hotels")
        print(f"Starting bulk email campaign to {total_hotels} hotels")
        
        for index, hotel in df.iterrows():
            # Skip if no email
            if pd.isna(hotel.get('email')) or not hotel.get('email'):
                logging.warning(f"No email found for {hotel.get('name', 'Unknown Hotel')}")
                continue
            
            # Prepare email content
            content = self.prepare_email_content(hotel, template_path)
            if content is None:
                continue
            
            # Send email
            if self.send_email(hotel['email'], subject, content, hotel.get('name', 'Unknown Hotel')):
                sent_count += 1
            else:
                failed_count += 1
            
            # Add delay to avoid being marked as spam
            time.sleep(delay)
            
            # Log progress
            if (index + 1) % 10 == 0:
                logging.info(f"Progress: {index + 1}/{total_hotels} emails processed")
        
        logging.info(f"Bulk email campaign completed. Sent: {sent_count}, Failed: {failed_count}")
        return True

# Initialize email automation
email_automation = EmailAutomation(EmailConfig)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/email-automation')
def email_automation_page():
    return render_template('email_automation.html')

@app.route('/send-bulk-emails', methods=['POST'])
def send_bulk_emails():
    try:
        data = request.get_json()
        dataset_path = data.get('dataset_path')
        template_path = data.get('template_path', 'templates/email_template.html')
        subject = data.get('subject', 'Partnership Opportunity with Uniresa')
        delay = data.get('delay', 2)
        
        # Validate inputs
        if not dataset_path:
            return jsonify({'error': 'Dataset path is required'}), 400
        
        if not os.path.exists(dataset_path):
            return jsonify({'error': 'Dataset file not found'}), 400
        
        # Start bulk email sending
        success = email_automation.bulk_send_emails(dataset_path, template_path, subject, delay)
        
        if success:
            return jsonify({
                'message': 'Bulk email campaign completed',
                'sent_count': len(email_automation.sent_emails),
                'failed_count': len(email_automation.failed_emails),
                'sent_emails': email_automation.sent_emails,
                'failed_emails': email_automation.failed_emails
            })
        else:
            return jsonify({'error': 'Failed to process bulk emails'}), 500
            
    except Exception as e:
        logging.error(f"Error in bulk email endpoint: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/email-status')
def email_status():
    return jsonify({
        'sent_count': len(email_automation.sent_emails),
        'failed_count': len(email_automation.failed_emails),
        'sent_emails': email_automation.sent_emails[-10:],  # Last 10 sent emails
        'failed_emails': email_automation.failed_emails[-10:]  # Last 10 failed emails
    })

@app.route('/upload-dataset', methods=['POST'])
def upload_dataset():
    try:
        if 'file' not in request.files:
            logging.error("No file in request")
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        logging.info(f"Received file: {file.filename}")
        
        if file.filename == '':
            logging.error("Empty filename")
            return jsonify({'error': 'No file selected'}), 400
        
        if not file.filename.endswith('.csv'):
            logging.error(f"Invalid file type: {file.filename}")
            return jsonify({'error': 'Only CSV files are allowed'}), 400
        
        # Save uploaded file
        upload_path = os.path.join('uploads', file.filename)
        os.makedirs('uploads', exist_ok=True)
        file.save(upload_path)
        logging.info(f"File saved to {upload_path}")
        
        # Validate dataset structure
        df = pd.read_csv(upload_path)
        required_columns = ['name', 'email']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        logging.info(f"Dataset loaded: {len(df)} rows, {len(df.columns)} columns")
        logging.info(f"Missing required columns: {missing_columns}")
        
        if missing_columns:
            return jsonify({
                'error': f'Missing required columns: {", ".join(missing_columns)}',
                'available_columns': list(df.columns)
            }), 400
        
        # Clean sample data to avoid JSON serialization issues
        sample_data = []
        try:
            for _, row in df.head(3).iterrows():
                clean_row = {}
                for col, val in row.items():
                    # Handle NaN values and convert to string if needed
                    if pd.isna(val):
                        clean_row[col] = ""
                    else:
                        clean_row[col] = str(val)[:100]  # Truncate long values
                sample_data.append(clean_row)
        except Exception as sample_error:
            logging.warning(f"Error creating sample data: {str(sample_error)}")
            sample_data = [{"note": "Sample data processing failed, but upload successful"}]
        
        response_data = {
            'message': 'Dataset uploaded successfully',
            'file_path': upload_path,
            'total_hotels': len(df),
            'columns': list(df.columns),
            'sample_data': sample_data
        }
        
        logging.info(f"Upload successful: {len(df)} hotels, {len(df.columns)} columns")
        return jsonify(response_data)
        
    except pd.errors.EmptyDataError:
        logging.error("CSV file is empty")
        return jsonify({'error': 'The CSV file is empty'}), 400
    except pd.errors.ParserError as e:
        logging.error(f"CSV parsing error: {str(e)}")
        return jsonify({'error': f'Invalid CSV format: {str(e)}'}), 400
    except Exception as e:
        logging.error(f"Error uploading dataset: {str(e)}")
        return jsonify({'error': f'Upload failed: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
