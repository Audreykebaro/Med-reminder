# 🏥 MedReminder - Medication Reminder App for Dementia Patients

A Flask-based web application designed to help people with dementia and their caregivers manage medications through WhatsApp reminders.

## 🌟 Features

- **User Authentication**: Secure login and registration system
- **Medication Management**: Add, edit, and track medications
- **WhatsApp Integration**: Automated reminders via WhatsApp using Twilio
- **Dementia-Friendly UI**: Large fonts, clear icons, and simple navigation
- **Real-time Reminders**: Background task system for timely notifications
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **MySQL Database**: Robust data storage with proper relationships

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- MySQL 8.0 or higher
- Twilio account (for WhatsApp integration)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd med_reminder
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up MySQL database**
   ```bash
   mysql -u root -p < init_database.sql
   ```

4. **Configure environment variables**
   ```bash
   cp env_example.txt .env
   # Edit .env with your configuration
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Access the application**
   - Open your browser and go to `http://localhost:5000`
   - Register a new account or login with demo credentials

## ⚙️ Configuration

### Environment Variables

Create a `.env` file with the following variables:

```env
# Flask Configuration
SECRET_KEY=your-super-secret-key-change-this-in-production
FLASK_ENV=development

# Database Configuration
DATABASE_URL=mysql://username:password@localhost/med_reminder

# Twilio Configuration for WhatsApp
TWILIO_ACCOUNT_SID=your_twilio_account_sid_here
TWILIO_AUTH_TOKEN=your_twilio_auth_token_here
TWILIO_PHONE_NUMBER=+14155238886
```

### Twilio WhatsApp Setup

1. Create a Twilio account at [twilio.com](https://www.twilio.com)
2. Get your Account SID and Auth Token from the Twilio Console
3. Set up WhatsApp Sandbox:
   - Go to Twilio Console > Messaging > Try it out > Send a WhatsApp message
   - Follow the instructions to join the sandbox
   - Use the provided number as `TWILIO_PHONE_NUMBER`

## 📱 How It Works

### For Patients with Dementia

1. **Simple Interface**: Large buttons, clear text, and intuitive navigation
2. **WhatsApp Reminders**: Receive medication reminders directly on your phone
3. **Visual Medication Cards**: Easy-to-read medication information with colors and icons
4. **Emergency Help**: Quick access to emergency contacts and help information

### For Caregivers

1. **Medication Management**: Add and manage multiple medications
2. **Reminder Tracking**: Monitor when reminders are sent and received
3. **User Management**: Set up accounts for family members
4. **Dosage Information**: Store detailed medication instructions

## 🏗️ Project Structure

```
med_reminder/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── init_database.sql      # One-shot idempotent DB init (schema, FKs, views)
├── env_example.txt        # Environment variables template
├── README.md             # This file
└── templates/            # HTML templates
    ├── base.html         # Base template with styling
    ├── login.html        # Login page
    ├── register.html     # Registration page
    ├── dashboard.html    # Main dashboard
    └── add_medication.html # Add medication form
```

## 🗄️ Database Schema

### Users Table
- `id`: Primary key
- `username`: Unique username
- `email`: Unique email address
- `password_hash`: Encrypted password
- `whatsapp_number`: Phone number for WhatsApp reminders
- `created_at`: Account creation timestamp

### Medications Table
- `id`: Primary key
- `name`: Medication name
- `dosage`: Dosage information
- `frequency`: How often to take
- `time_of_day`: Time to take medication
- `user_id`: Foreign key to users table
- `is_active`: Whether medication is active
- `created_at`: Medication creation timestamp

### Reminders Table
- `id`: Primary key
- `medication_id`: Foreign key to medications table
- `scheduled_time`: When reminder should be sent
- `sent`: Whether reminder was sent
- `sent_at`: When reminder was actually sent
- `created_at`: Reminder creation timestamp

## 🔧 API Endpoints

- `GET /` - Redirect to dashboard or login
- `GET/POST /login` - User login
- `GET/POST /register` - User registration
- `GET /dashboard` - Main dashboard (requires login)
- `GET/POST /add_medication` - Add new medication (requires login)
- `POST /delete_medication/<id>` - Deactivate medication (requires login)
- `GET /logout` - User logout (requires login)

## 🎨 UI/UX Features

### Accessibility Design
- **Large Fonts**: 18px base font size for better readability
- **High Contrast**: Clear color scheme with good contrast ratios
- **Simple Navigation**: Minimal, intuitive interface
- **Visual Cues**: Icons and colors to aid recognition
- **Responsive Design**: Works on all device sizes

### Color Scheme
- **Primary**: Green (#4CAF50) - Health and safety
- **Secondary**: Blue (#2196F3) - Trust and reliability
- **Accent**: Orange (#FF9800) - Attention and warmth
- **Success**: Green (#4CAF50) - Positive actions
- **Warning**: Orange (#ff9800) - Important notices
- **Danger**: Red (#f44336) - Critical actions

## 🔒 Security Features

- **Password Hashing**: Secure password storage using Werkzeug
- **Session Management**: Flask-Login for secure sessions
- **Input Validation**: Form validation and sanitization
- **SQL Injection Protection**: SQLAlchemy ORM prevents SQL injection
- **CSRF Protection**: Built-in CSRF protection with Flask-WTF

## 🚀 Deployment

### Local Development
```bash
python app.py
```

### Production Deployment
1. Set `FLASK_ENV=production` in environment variables
2. Use a production WSGI server (Gunicorn, uWSGI)
3. Set up a reverse proxy (Nginx, Apache)
4. Use a production MySQL server
5. Set up SSL/TLS certificates
6. Configure proper logging and monitoring

### Docker Deployment
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "app.py"]
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Flask**: Web framework
- **Bootstrap**: UI framework
- **Font Awesome**: Icons
- **Twilio**: WhatsApp integration
- **MySQL**: Database

## 📞 Support

For support and questions:
- Create an issue in the repository
- Contact the development team
- Check the documentation

## 🔮 Future Enhancements

- [ ] Email reminders as backup
- [ ] Medication interaction warnings
- [ ] Caregiver dashboard
- [ ] Medication history tracking
- [ ] Voice reminders
- [ ] Mobile app version
- [ ] Integration with pharmacy systems
- [ ] Emergency contact management
- [ ] Medication refill reminders
- [ ] Health metrics tracking

---

**Made with ❤️ for better healthcare management**


