-- Idempotent database initialization for Med Reminder
-- Drops and recreates schema, FKs with CASCADE, indexes, and views

-- Create database if missing and switch to it
CREATE DATABASE IF NOT EXISTS med_reminder;
USE med_reminder;

-- Drop views first to avoid dependency errors
DROP VIEW IF EXISTS pending_reminders;
DROP VIEW IF EXISTS active_medications;

-- Drop tables in dependency order (children first)
DROP TABLE IF EXISTS reminder;
DROP TABLE IF EXISTS medication;
DROP TABLE IF EXISTS user;

-- Recreate user table
CREATE TABLE user (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(120) NOT NULL,
    whatsapp_number VARCHAR(20) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Recreate medication table with CASCADE on user deletion
CREATE TABLE medication (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    dosage VARCHAR(50) NOT NULL,
    frequency VARCHAR(50) NOT NULL,
    time_of_day VARCHAR(20) NOT NULL,
    user_id INT NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT medication_user_fk FOREIGN KEY (user_id) REFERENCES user(id) ON DELETE CASCADE
);

-- Recreate reminder table with CASCADE on both FKs
CREATE TABLE reminder (
    id INT AUTO_INCREMENT PRIMARY KEY,
    medication_id INT NOT NULL,
    user_id INT NOT NULL,
    scheduled_time DATETIME NOT NULL,
    sent BOOLEAN DEFAULT FALSE,
    sent_at DATETIME NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT reminder_medication_fk FOREIGN KEY (medication_id) REFERENCES medication(id) ON DELETE CASCADE,
    CONSTRAINT reminder_user_fk FOREIGN KEY (user_id) REFERENCES user(id) ON DELETE CASCADE
);

-- Indexes
CREATE INDEX idx_user_username ON user(username);
CREATE INDEX idx_user_email ON user(email);
CREATE INDEX idx_medication_user_id ON medication(user_id);
CREATE INDEX idx_medication_active ON medication(is_active);
CREATE INDEX idx_reminder_medication_id ON reminder(medication_id);
CREATE INDEX idx_reminder_user_id ON reminder(user_id);
CREATE INDEX idx_reminder_scheduled_time ON reminder(scheduled_time);
CREATE INDEX idx_reminder_sent ON reminder(sent);

-- Seed demo data (safe to rerun due to unique constraints)
INSERT IGNORE INTO user (id, username, email, password_hash, whatsapp_number) VALUES
    (1, 'demo_user', 'demo@example.com', 'pbkdf2:sha256:600000$demo_hash', '254712345678');

-- Views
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

CREATE VIEW pending_reminders AS
SELECT 
    r.id,
    r.scheduled_time,
    r.user_id,
    m.name AS medication_name,
    m.dosage,
    m.time_of_day,
    u.whatsapp_number,
    u.username
FROM reminder r
JOIN medication m ON r.medication_id = m.id
JOIN user u ON r.user_id = u.id
WHERE r.sent = FALSE AND r.scheduled_time <= NOW();


