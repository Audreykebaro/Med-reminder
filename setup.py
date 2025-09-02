#!/usr/bin/env python3
"""
Setup script for MedReminder application
"""

import os
import sys
import subprocess
import mysql.connector
from mysql.connector import Error

def print_banner():
    """Print application banner"""
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║                    🏥 MedReminder Setup                     ║
    ║              Medication Reminder for Dementia Patients      ║
    ╚══════════════════════════════════════════════════════════════╝
    """)

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Error: Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        sys.exit(1)
    print(f"✅ Python version: {sys.version.split()[0]}")

def install_dependencies():
    """Install Python dependencies"""
    print("\n📦 Installing Python dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
    except subprocess.CalledProcessError:
        print("❌ Error installing dependencies")
        sys.exit(1)

def setup_database():
    """Set up MySQL database"""
    print("\n🗄️ Setting up MySQL database...")
    
    # Get database credentials
    host = input("Enter MySQL host (default: localhost): ").strip() or "localhost"
    user = input("Enter MySQL username (default: root): ").strip() or "root"
    password = input("Enter MySQL password: ").strip()
    database = "med_reminder"
    
    try:
        # Connect to MySQL
        connection = mysql.connector.connect(
            host=host,
            user=user,
            password=password
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Create database
            print("Creating database...")
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database}")
            cursor.execute(f"USE {database}")
            
            # Read and execute SQL file
            with open('database_setup.sql', 'r') as file:
                sql_commands = file.read().split(';')
                
            for command in sql_commands:
                if command.strip():
                    cursor.execute(command)
            
            connection.commit()
            print("✅ Database setup completed")
            
            # Save database URL to .env
            database_url = f"mysql://{user}:{password}@{host}/{database}"
            return database_url
            
    except Error as e:
        print(f"❌ Database error: {e}")
        return None
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def create_env_file(database_url):
    """Create .env file with configuration"""
    print("\n⚙️ Creating environment configuration...")
    
    secret_key = input("Enter a secret key for Flask (or press Enter for default): ").strip()
    if not secret_key:
        secret_key = "your-super-secret-key-change-this-in-production"
    
    twilio_sid = input("Enter Twilio Account SID (optional): ").strip()
    twilio_token = input("Enter Twilio Auth Token (optional): ").strip()
    twilio_phone = input("Enter Twilio Phone Number (optional): ").strip()
    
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
    
    print("✅ Environment file created")

def main():
    """Main setup function"""
    print_banner()
    
    print("🚀 Starting MedReminder setup...")
    
    # Check Python version
    check_python_version()
    
    # Install dependencies
    install_dependencies()
    
    # Setup database
    database_url = setup_database()
    if not database_url:
        print("❌ Database setup failed. Please check your MySQL configuration.")
        sys.exit(1)
    
    # Create .env file
    create_env_file(database_url)
    
    print("\n" + "="*60)
    print("🎉 Setup completed successfully!")
    print("="*60)
    print("\n📋 Next steps:")
    print("1. Configure your Twilio account for WhatsApp integration")
    print("2. Run the application: python app.py")
    print("3. Open your browser and go to: http://localhost:5000")
    print("4. Register a new account or use demo credentials")
    print("\n📚 For more information, see README.md")
    print("\n🔧 To configure Twilio WhatsApp:")
    print("   - Go to https://www.twilio.com")
    print("   - Create an account and get your credentials")
    print("   - Set up WhatsApp Sandbox in the Twilio Console")
    print("   - Update the .env file with your credentials")

if __name__ == "__main__":
    main()


