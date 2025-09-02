-- Fix the reminder table by adding the missing user_id column
USE med_reminder;

-- Add user_id column to reminder table
ALTER TABLE reminder ADD COLUMN user_id INT NOT NULL AFTER medication_id;

-- Add foreign key constraint
ALTER TABLE reminder ADD CONSTRAINT fk_reminder_user 
FOREIGN KEY (user_id) REFERENCES user(id) ON DELETE CASCADE;

-- Update existing reminders to have user_id (assuming they belong to user_id 1)
UPDATE reminder r 
JOIN medication m ON r.medication_id = m.id 
SET r.user_id = m.user_id;

-- Create index for the new column
CREATE INDEX idx_reminder_user_id ON reminder(user_id);

-- Update the pending_reminders view to include user_id
DROP VIEW IF EXISTS pending_reminders;
CREATE VIEW pending_reminders AS
SELECT 
    r.id,
    r.scheduled_time,
    r.user_id,
    m.name as medication_name,
    m.dosage,
    m.time_of_day,
    u.whatsapp_number,
    u.username
FROM reminder r
JOIN medication m ON r.medication_id = m.id
JOIN user u ON r.user_id = u.id
WHERE r.sent = FALSE AND r.scheduled_time <= NOW();
