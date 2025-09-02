-- Check current foreign key constraints
USE med_reminder;

-- Show current table structure
SHOW CREATE TABLE reminder;
SHOW CREATE TABLE medication;

-- Check if CASCADE constraints exist
SELECT 
    CONSTRAINT_NAME,
    TABLE_NAME,
    COLUMN_NAME,
    REFERENCED_TABLE_NAME,
    REFERENCED_COLUMN_NAME,
    DELETE_RULE
FROM information_schema.KEY_COLUMN_USAGE 
WHERE TABLE_SCHEMA = 'med_reminder' 
AND REFERENCED_TABLE_NAME IS NOT NULL;

-- If CASCADE constraints don't exist, drop and recreate them
-- First, drop existing foreign keys
ALTER TABLE reminder DROP FOREIGN KEY IF EXISTS reminder_ibfk_1;
ALTER TABLE reminder DROP FOREIGN KEY IF EXISTS reminder_ibfk_2;
ALTER TABLE medication DROP FOREIGN KEY IF EXISTS medication_ibfk_1;

-- Add CASCADE constraints
ALTER TABLE medication 
ADD CONSTRAINT medication_user_fk 
FOREIGN KEY (user_id) REFERENCES user(id) ON DELETE CASCADE;

ALTER TABLE reminder 
ADD CONSTRAINT reminder_medication_fk 
FOREIGN KEY (medication_id) REFERENCES medication(id) ON DELETE CASCADE;

ALTER TABLE reminder 
ADD CONSTRAINT reminder_user_fk 
FOREIGN KEY (user_id) REFERENCES user(id) ON DELETE CASCADE;

-- Verify the constraints
SHOW CREATE TABLE reminder;
SHOW CREATE TABLE medication;
