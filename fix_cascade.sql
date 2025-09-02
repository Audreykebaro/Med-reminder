-- Fix foreign key constraints to use CASCADE deletion
USE med_reminder;

-- Drop existing foreign key constraints
ALTER TABLE reminder DROP FOREIGN KEY reminder_ibfk_1;

-- Recreate foreign key constraint with CASCADE
ALTER TABLE reminder ADD CONSTRAINT reminder_ibfk_1 
FOREIGN KEY (medication_id) REFERENCES medication(id) ON DELETE CASCADE;

-- Also fix the user_id foreign key (drop if exists, ignore error if it doesn't)
-- Note: We'll handle this manually if needed
-- ALTER TABLE reminder DROP FOREIGN KEY fk_reminder_user;

-- Recreate user foreign key constraint with CASCADE
ALTER TABLE reminder ADD CONSTRAINT fk_reminder_user 
FOREIGN KEY (user_id) REFERENCES user(id) ON DELETE CASCADE;

-- Update the medication foreign key to also use CASCADE
ALTER TABLE medication DROP FOREIGN KEY medication_ibfk_1;

-- Recreate medication foreign key constraint with CASCADE
ALTER TABLE medication ADD CONSTRAINT medication_ibfk_1 
FOREIGN KEY (user_id) REFERENCES user(id) ON DELETE CASCADE;

-- Verify the constraints
SHOW CREATE TABLE reminder;
SHOW CREATE TABLE medication;
