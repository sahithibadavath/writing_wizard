-- Create database and submissions table for Writing Wizard
CREATE DATABASE IF NOT EXISTS writing_wizard;
USE writing_wizard;

CREATE TABLE IF NOT EXISTS submissions (
  id INT AUTO_INCREMENT PRIMARY KEY,
  text LONGTEXT NOT NULL,
  sentiment VARCHAR(20),
  confidence FLOAT,
  word_count INT,
  keywords TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
