-- Create the database
CREATE DATABASE IF NOT EXISTS med_reminder;
USE med_reminder;

-- Create users table
CREATE TABLE IF NOT EXISTS user (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(120) NOT NULL,
    whatsapp_number VARCHAR(20) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Create medications table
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
);

-- Create reminders table
CREATE TABLE IF NOT EXISTS reminder (
    id INT AUTO_INCREMENT PRIMARY KEY,
    medication_id INT NOT NULL,
    scheduled_time DATETIME NOT NULL,
    sent BOOLEAN DEFAULT FALSE,
    sent_at DATETIME NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (medication_id) REFERENCES medication(id) ON DELETE CASCADE
);

-- Create indexes for better performance
CREATE INDEX idx_user_username ON user(username);
CREATE INDEX idx_user_email ON user(email);
CREATE INDEX idx_medication_user_id ON medication(user_id);
CREATE INDEX idx_medication_active ON medication(is_active);
CREATE INDEX idx_reminder_medication_id ON reminder(medication_id);
CREATE INDEX idx_reminder_scheduled_time ON reminder(scheduled_time);
CREATE INDEX idx_reminder_sent ON reminder(sent);

-- Insert sample data (optional)
INSERT INTO user (username, email, password_hash, whatsapp_number) VALUES
('demo_user', 'demo@example.com', 'pbkdf2:sha256:600000$demo_hash', '+1234567890');

INSERT INTO medication (name, dosage, frequency, time_of_day, user_id) VALUES
('Aspirin', '100mg tablet', 'Once daily', '08:00', 1),
('Vitamin D', '1000 IU', 'Once daily', '09:00', 1),
('Blood Pressure Med', '10mg tablet', 'Twice daily', '08:00', 1);

-- Create a view for active medications with user info
CREATE VIEW active_medications AS
SELECT 
    m.id,
    m.name,
    m.dosage,
    m.frequency,
    m.time_of_day,
    u.username,
    u.whatsapp_number
FROM medication m
JOIN user u ON m.user_id = u.id
WHERE m.is_active = TRUE;

-- Create a view for pending reminders
CREATE VIEW pending_reminders AS
SELECT 
    r.id,
    r.scheduled_time,
    m.name as medication_name,
    m.dosage,
    m.time_of_day,
    u.whatsapp_number,
    u.username
FROM reminder r
JOIN medication m ON r.medication_id = m.id
JOIN user u ON m.user_id = u.id
WHERE r.sent = FALSE AND r.scheduled_time <= NOW();


