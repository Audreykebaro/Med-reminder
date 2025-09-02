#!/usr/bin/env python3
"""
Database verification script for MedReminder
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import app, db, User, Medication, Reminder
from datetime import datetime

def check_database():
    """Check database structure and data"""
    
    print("🔍 Checking MedReminder Database")
    print("=" * 50)
    
    with app.app_context():
        try:
            # Check if tables exist
            print("📋 Checking tables...")
            
            # Test user query
            users = User.query.all()
            print(f"✅ Users table: {len(users)} users found")
            
            # Test medication query
            medications = Medication.query.all()
            print(f"✅ Medications table: {len(medications)} medications found")
            
            # Test reminder query
            reminders = Reminder.query.all()
            print(f"✅ Reminders table: {len(reminders)} reminders found")
            
            # Show sample data
            if users:
                print(f"\n👥 Sample User: {users[0].username} ({users[0].whatsapp_number})")
            
            if medications:
                print(f"💊 Sample Medication: {medications[0].name} at {medications[0].time_of_day}")
            
            if reminders:
                print(f"⏰ Sample Reminder: {reminders[0].scheduled_time} (sent: {reminders[0].sent})")
            
            # Check relationships
            print(f"\n🔗 Checking relationships...")
            for medication in medications:
                user = db.session.get(User, medication.user_id)
                if user:
                    print(f"✅ Medication '{medication.name}' belongs to user '{user.username}'")
                else:
                    print(f"❌ Medication '{medication.name}' has invalid user_id: {medication.user_id}")
            
            for reminder in reminders:
                medication = db.session.get(Medication, reminder.medication_id)
                if medication:
                    print(f"✅ Reminder at {reminder.scheduled_time} for medication '{medication.name}'")
                else:
                    print(f"❌ Reminder has invalid medication_id: {reminder.medication_id}")
            
            print(f"\n🎉 Database check completed successfully!")
            
        except Exception as e:
            print(f"❌ Database check failed: {e}")
            import traceback
            traceback.print_exc()

def test_medication_creation():
    """Test creating a medication and reminder"""
    
    print(f"\n🧪 Testing Medication Creation")
    print("=" * 50)
    
    with app.app_context():
        try:
            # Get first user
            user = User.query.first()
            if not user:
                print("❌ No users found in database")
                return
            
            print(f"👤 Using user: {user.username}")
            
            # Create a test medication
            test_medication = Medication(
                name="Test Medication",
                dosage="10mg",
                frequency="Once daily",
                time_of_day="14:00",
                user_id=user.id
            )
            
            db.session.add(test_medication)
            db.session.commit()
            
            print(f"✅ Created medication: {test_medication.name} (ID: {test_medication.id})")
            
            # Create a reminder for 2 minutes from now
            from datetime import datetime, timedelta
            reminder_time = datetime.now() + timedelta(minutes=2)
            
            test_reminder = Reminder(
                medication_id=test_medication.id,
                user_id=user.id,
                scheduled_time=reminder_time
            )
            
            db.session.add(test_reminder)
            db.session.commit()
            
            print(f"✅ Created reminder for {reminder_time.strftime('%H:%M')}")
            
            # Clean up test data
            db.session.delete(test_reminder)
            db.session.delete(test_medication)
            db.session.commit()
            
            print(f"🧹 Cleaned up test data")
            
        except Exception as e:
            print(f"❌ Test failed: {e}")
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    check_database()
    test_medication_creation()
    
    print(f"\n📝 Next Steps:")
    print("1. The application should now work correctly")
    print("2. Try adding a medication through the web interface")
    print("3. Check the countdown timer on the dashboard")
    print("4. Wait for SMS reminders (if configured)")
