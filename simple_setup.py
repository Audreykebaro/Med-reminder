#!/usr/bin/env python3
"""
Simple setup script for MedReminder
"""

import os

def create_env_file():
    """Create .env file with configuration"""
    print("🏥 MedReminder Simple Setup")
    print("="*40)
    
    # Get database credentials
    host = input("Enter MySQL host (default: localhost): ").strip() or "localhost"
    user = input("Enter MySQL username (default: root): ").strip() or "root"
    password = input("Enter MySQL password: ").strip()
    database = "med_reminder"
    
    secret_key = input("Enter a secret key for Flask (or press Enter for default): ").strip()
    if not secret_key:
        secret_key = "your-super-secret-key-change-this-in-production"
    
    twilio_sid = input("Enter Twilio Account SID (optional): ").strip()
    twilio_token = input("Enter Twilio Auth Token (optional): ").strip()
    twilio_phone = input("Enter Twilio Phone Number (optional): ").strip()
    
    # Create database URL
    database_url = f"mysql://{user}:{password}@{host}/{database}"
    
    env_content = f"""# Flask Configuration
SECRET_KEY={secret_key}
FLASK_ENV=development

# Database Configuration
DATABASE_URL={database_url}

# Twilio Configuration for WhatsApp
TWILIO_ACCOUNT_SID={twilio_sid or 'your_twilio_account_sid_here'}
TWILIO_AUTH_TOKEN={twilio_token or 'your_twilio_auth_token_here'}
TWILIO_PHONE_NUMBER={twilio_phone or '+14155238886'}
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("✅ Environment file created successfully!")
    
    print("\n📋 Next steps:")
    print("1. Set up the MySQL database manually:")
    print("   - Open MySQL Workbench or MySQL command line")
    print("   - Create database: CREATE DATABASE med_reminder;")
    print("   - Run the SQL commands from database_setup.sql")
    print("2. Run the application: python app.py")
    print("3. Open your browser and go to: http://localhost:5000")
    print("4. Register a new account")
    
    print("\n🔧 To find MySQL executable:")
    print("   - Look in: C:\\Program Files\\MySQL\\MySQL Server 8.0\\bin\\")
    print("   - Or: C:\\Program Files (x86)\\MySQL\\MySQL Server 8.0\\bin\\")
    print("   - Add the bin folder to your PATH environment variable")

if __name__ == "__main__":
    create_env_file()

