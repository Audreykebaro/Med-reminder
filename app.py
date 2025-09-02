from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os
import time
import threading
import schedule
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key-here')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'mysql+mysqlconnector://root:password@localhost:3306/med_reminder')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Initialize Africa's Talking SMS client
africastalking_username = os.getenv('AFRICASTALKING_USERNAME')
africastalking_api_key = os.getenv('AFRICASTALKING_API_KEY')

sms = None
if africastalking_username and africastalking_api_key:
    try:
        import africastalking
        africastalking.initialize(africastalking_username, africastalking_api_key)
        sms = africastalking.SMS
        print("✅ Africa's Talking SMS client initialized successfully")
    except Exception as e:
        print(f"⚠️ Africa's Talking initialization failed: {e}")
        print("📱 SMS reminders will be simulated in demo mode")
        sms = None
else:
    print("⚠️ Africa's Talking credentials not found. SMS reminders will be simulated.")

# Database Models
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    whatsapp_number = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Medication(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    dosage = db.Column(db.String(50), nullable=False)
    frequency = db.Column(db.String(50), nullable=False)
    time_of_day = db.Column(db.String(10), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id', ondelete='CASCADE'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Reminder(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    medication_id = db.Column(db.Integer, db.ForeignKey('medication.id', ondelete='CASCADE'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id', ondelete='CASCADE'), nullable=False)
    scheduled_time = db.Column(db.DateTime, nullable=False)
    sent = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

def send_sms_reminder(phone_number, medication_name, dosage, time_of_day):
    """Send SMS reminder using Africa's Talking"""
    if sms:
        try:
            # Validate phone number format for Africa's Talking
            # Remove any non-digit characters and ensure it starts with country code
            clean_number = ''.join(filter(str.isdigit, str(phone_number)))
            
            # If it doesn't start with 254, add it
            if not clean_number.startswith('254'):
                if clean_number.startswith('0'):
                    clean_number = '254' + clean_number[1:]
                elif clean_number.startswith('7') or clean_number.startswith('1'):
                    clean_number = '254' + clean_number
                else:
                    clean_number = '254' + clean_number
            
            # Ensure it's exactly 12 digits (254 + 9 digits)
            if len(clean_number) != 12:
                print(f"❌ Invalid phone number format: {phone_number} -> {clean_number}")
                return False
            
            # Convert to international format with + for Africa's Talking
            international_number = '+' + clean_number
            
            message = f"💊 MedReminder: Time to take {medication_name} ({dosage}) at {time_of_day}. Reply 'TAKEN' to confirm."
            
            # Send SMS using Africa's Talking with optional shortcode/alphanumeric sender
            sender_id = os.getenv('AT_SENDER_ID', '')
            if sender_id:
                response = sms.send(message, [international_number], sender_id=sender_id)
            else:
                response = sms.send(message, [international_number])
            
            if response['SMSMessageData']['Recipients'][0]['status'] == 'Success':
                print(f"✅ SMS sent successfully to {international_number}")
                return True
            else:
                print(f"❌ Failed to send SMS to {international_number}")
                return False
                
        except Exception as e:
            print(f"❌ Error sending SMS: {e}")
            # Log the specific error for debugging
            if "Invalid phone number" in str(e):
                print(f"💡 Phone number format issue: {international_number}")
                print("💡 Africa's Talking expects: +254712345678 format")
            elif "Authentication" in str(e) or "credentials" in str(e).lower():
                print("💡 Check your Africa's Talking credentials in .env file")
            elif "balance" in str(e).lower() or "credit" in str(e).lower():
                print("💡 Check your Africa's Talking account balance")
            return False
    else:
        # Simulate SMS for demo purposes
        print(f"📱 [DEMO SMS] To: +{phone_number}")
        print(f"💊 MedReminder: Time to take {medication_name} ({dosage}) at {time_of_day}")
        print("Reply 'TAKEN' to confirm.")
        return True

def check_and_send_reminders():
    """Check for due reminders and send SMS"""
    while True:
        try:
            with app.app_context():
                current_time = datetime.now()
                
                # Query for due reminders without user_id
                due_reminders = Reminder.query.filter(
                    Reminder.scheduled_time <= current_time,
                    Reminder.sent == False
                ).all()
                
                for reminder in due_reminders:
                    medication = db.session.get(Medication, reminder.medication_id)
                    
                    if medication:
                        # Get user from medication
                        user = db.session.get(User, medication.user_id)
                        
                        if user:
                            success = send_sms_reminder(
                                user.whatsapp_number,
                                medication.name,
                                medication.dosage,
                                medication.time_of_day
                            )
                            
                            if success:
                                reminder.sent = True
                                db.session.commit()
                                print(f"✅ Reminder sent for {medication.name}")
                            else:
                                print(f"❌ Failed to send reminder for {medication.name}")
            
            time.sleep(60)  # Check every minute
            
        except Exception as e:
            print(f"❌ Error in reminder check: {e}")
            time.sleep(60)

# Start reminder thread
reminder_thread = threading.Thread(target=check_and_send_reminders, daemon=True)
reminder_thread.start()

# Routes
@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        whatsapp_number = request.form['whatsapp_number']
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'error')
            return render_template('register.html')
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered', 'error')
            return render_template('register.html')
        
        user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password),
            whatsapp_number=whatsapp_number
        )
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/dashboard')
@login_required
def dashboard():
    medications = Medication.query.filter_by(user_id=current_user.id).all()
    return render_template('dashboard.html', medications=medications)

@app.route('/add_medication', methods=['GET', 'POST'])
@login_required
def add_medication():
    if request.method == 'POST':
        medication = Medication(
            name=request.form['name'],
            dosage=request.form['dosage'],
            frequency=request.form['frequency'],
            time_of_day=request.form['time_of_day'],
            user_id=current_user.id
        )
        db.session.add(medication)
        db.session.commit()
        
        # Create reminder for the medication
        from datetime import datetime, timedelta
        
        # Parse the time and create a reminder for today
        time_parts = medication.time_of_day.split(':')
        reminder_time = datetime.now().replace(
            hour=int(time_parts[0]), 
            minute=int(time_parts[1]), 
            second=0, 
            microsecond=0
        )
        
        # If the time has already passed today, set it for tomorrow
        if reminder_time <= datetime.now():
            reminder_time += timedelta(days=1)
        
        reminder = Reminder(
            medication_id=medication.id,
            user_id=current_user.id,
            scheduled_time=reminder_time
        )
        db.session.add(reminder)
        db.session.commit()
        
        flash('Medication added successfully! Reminder scheduled.', 'success')
        return redirect(url_for('dashboard'))
    
    # Set default time to current time
    from datetime import datetime
    default_time = datetime.now().strftime('%H:%M')
    return render_template('add_medication.html', default_time=default_time)

@app.route('/delete_medication/<int:medication_id>', methods=['POST'])
@login_required
def delete_medication(medication_id):
    medication = db.session.get(Medication, medication_id)
    if not medication:
        flash('Medication not found!', 'error')
        return redirect(url_for('dashboard'))
    
    if medication.user_id == current_user.id:
        # Delete the medication (CASCADE will handle reminders automatically)
        db.session.delete(medication)
        db.session.commit()
        flash('Medication and associated reminders removed successfully!', 'success')
    else:
        flash('You can only delete your own medications!', 'error')
    return redirect(url_for('dashboard'))

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

# Delivery reports endpoint (mirrors Node.js example)
@app.route('/delivery-reports', methods=['POST'])
def delivery_reports():
    try:
        data = request.get_json(silent=True) or request.form.to_dict(flat=False) or {}
        print('Received report:', data)
        return ('', 200)
    except Exception as e:
        print('Error handling delivery report:', e)
        return jsonify({'error': 'invalid payload'}), 400

if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    # Call a one-time SMS send after server starts (mirrors tutorial's sendSMS())
    def _start_and_send():
        # Start Flask server non-blocking is complex in single file; send just before run
        try:
            target_phone = os.getenv('AT_PHONE') or os.getenv('TEST_PHONE') or '+2547XXXXXXX'
            if sms and target_phone and 'XXXX' not in target_phone:
                # Minimal demo message, optional sender ID via env AT_SENDER_ID
                sender_id = os.getenv('AT_SENDER_ID', '')
                message = "Hey AT Ninja! Wassup..."
                # Normalize as we do in send_sms_reminder
                clean_number = ''.join(filter(str.isdigit, str(target_phone)))
                if not clean_number.startswith('254'):
                    if clean_number.startswith('0'):
                        clean_number = '254' + clean_number[1:]
                    elif clean_number.startswith('7') or clean_number.startswith('1'):
                        clean_number = '254' + clean_number
                    else:
                        clean_number = '254' + clean_number
                if len(clean_number) == 12:
                    international_number = '+' + clean_number
                    try:
                        if sender_id:
                            response = sms.send(message, [international_number], sender_id=sender_id)
                        else:
                            response = sms.send(message, [international_number])
                        print('Startup SMS send result:', response)
                    except Exception as e:
                        print('Startup SMS send failed:', e)
                else:
                    print('Startup SMS skipped: invalid phone number', target_phone)
            else:
                print('Startup SMS skipped: sms not initialized or phone missing')
        except Exception as e:
            print('Startup SMS error:', e)

    _start_and_send()
    app.run(debug=True)
