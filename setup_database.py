#!/usr/bin/env python3
"""
Database setup script for MedReminder
"""

import mysql.connector
from mysql.connector import Error
import getpass

def setup_database():
    """Set up MySQL database and tables"""
    print("🏥 MedReminder Database Setup")
    print("="*40)
    
    # Get database credentials
    host = input("Enter MySQL host (default: localhost): ").strip() or "localhost"
    user = input("Enter MySQL username (default: root): ").strip() or "root"
    password = getpass.getpass("Enter MySQL password: ")
    database = "med_reminder"
    
    try:
        # Connect to MySQL
        print(f"Connecting to MySQL at {host}...")
        connection = mysql.connector.connect(
            host=host,
            user=user,
            password=password
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Create database
            print(f"Creating database '{database}'...")
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database}")
            cursor.execute(f"USE {database}")
            
            # Create tables
            print("Creating tables...")
            
            # Users table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS user (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    username VARCHAR(80) UNIQUE NOT NULL,
                    email VARCHAR(120) UNIQUE NOT NULL,
                    password_hash VARCHAR(120) NOT NULL,
                    whatsapp_number VARCHAR(20) NOT NULL,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Medications table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS medication (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    dosage VARCHAR(50) NOT NULL,
                    frequency VARCHAR(50) NOT NULL,
                    time_of_day VARCHAR(20) NOT NULL,
                    user_id INT NOT NULL,
                    is_active BOOLEAN DEFAULT TRUE,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES user(id) ON DELETE CASCADE
                )
            """)
            
            # Reminders table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS reminder (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    medication_id INT NOT NULL,
                    scheduled_time DATETIME NOT NULL,
                    sent BOOLEAN DEFAULT FALSE,
                    sent_at DATETIME NULL,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (medication_id) REFERENCES medication(id) ON DELETE CASCADE
                )
            """)
            
            # Create indexes
            print("Creating indexes...")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_user_username ON user(username)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_user_email ON user(email)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_medication_user_id ON medication(user_id)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_medication_active ON medication(is_active)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_reminder_medication_id ON reminder(medication_id)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_reminder_scheduled_time ON reminder(scheduled_time)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_reminder_sent ON reminder(sent)")
            
            connection.commit()
            print("✅ Database setup completed successfully!")
            
            # Create .env file with database URL
            database_url = f"mysql://{user}:{password}@{host}/{database}"
            create_env_file(database_url)
            
            return True
            
    except Error as e:
        print(f"❌ Database error: {e}")
        return False
    finally:
        if 'connection' in locals() and connection.is_connected():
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
    print("🚀 Starting MedReminder database setup...")
    
    success = setup_database()
    
    if success:
        print("\n" + "="*50)
        print("🎉 Database setup completed successfully!")
        print("="*50)
        print("\n📋 Next steps:")
        print("1. Run the application: python app.py")
        print("2. Open your browser and go to: http://localhost:5000")
        print("3. Register a new account")
        print("\n📚 For more information, see README.md")
    else:
        print("\n❌ Database setup failed. Please check your MySQL configuration.")

if __name__ == "__main__":
    main()

