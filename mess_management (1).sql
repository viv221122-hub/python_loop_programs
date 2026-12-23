-- ============================================================
-- MESS MANAGEMENT SYSTEM
-- Complete MySQL 8.0 project in one file
-- File: mess_management.sql
--
-- Run from Windows CMD / PowerShell:
--   mysql -u root -p < mess_management.sql
--
-- If using PowerShell and input redirection fails:
--   cmd /c 'mysql -u root -p < "C:\full\path\mess_management.sql"'
-- ============================================================

CREATE DATABASE IF NOT EXISTS mess_management;
USE mess_management;

-- ============================================================
-- 1. TABLES AND RELATIONSHIPS
-- ============================================================

CREATE TABLE IF NOT EXISTS students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    phone VARCHAR(15),
    gender ENUM('Male', 'Female', 'Other'),
    department VARCHAR(50),
    admission_date DATE
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS mess_plans (
    plan_id INT AUTO_INCREMENT PRIMARY KEY,
    plan_name VARCHAR(50) NOT NULL UNIQUE,
    duration_days INT NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    CHECK (duration_days > 0),
    CHECK (price > 0)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS subscriptions (
    subscription_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    plan_id INT NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    status ENUM('Active', 'Expired', 'Cancelled') NOT NULL DEFAULT 'Active',
    CONSTRAINT fk_sub_student FOREIGN KEY (student_id)
        REFERENCES students(student_id),
    CONSTRAINT fk_sub_plan FOREIGN KEY (plan_id)
        REFERENCES mess_plans(plan_id),
    CHECK (end_date >= start_date),

    -- Optimization index 1: supports filtering active subscriptions
    -- and searching their expiry-date range.
    INDEX idx_subscription_status_enddate (status, end_date),
    INDEX idx_subscription_student (student_id),
    INDEX idx_subscription_plan (plan_id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS meal_types (
    meal_type_id INT AUTO_INCREMENT PRIMARY KEY,
    meal_name VARCHAR(30) NOT NULL UNIQUE,
    start_time TIME,
    end_time TIME
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS meal_sessions (
    session_id INT AUTO_INCREMENT PRIMARY KEY,
    session_date DATE NOT NULL,
    meal_type_id INT NOT NULL,
    CONSTRAINT fk_session_meal_type FOREIGN KEY (meal_type_id)
        REFERENCES meal_types(meal_type_id),
    UNIQUE KEY uq_session_date_meal (session_date, meal_type_id),
    INDEX idx_meal_session_date (session_date)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS menu_items (
    item_id INT AUTO_INCREMENT PRIMARY KEY,
    item_name VARCHAR(100) NOT NULL,
    category VARCHAR(50),
    price DECIMAL(8,2) NOT NULL DEFAULT 0,
    CHECK (price >= 0)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS session_menu_items (
    session_id INT NOT NULL,
    item_id INT NOT NULL,
    PRIMARY KEY (session_id, item_id),
    CONSTRAINT fk_smi_session FOREIGN KEY (session_id)
        REFERENCES meal_sessions(session_id),
    CONSTRAINT fk_smi_item FOREIGN KEY (item_id)
        REFERENCES menu_items(item_id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS attendance (
    attendance_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    session_id INT NOT NULL,
    attendance_status ENUM('Present', 'Absent') NOT NULL,
    marked_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_att_student FOREIGN KEY (student_id)
        REFERENCES students(student_id),
    CONSTRAINT fk_att_session FOREIGN KEY (session_id)
        REFERENCES meal_sessions(session_id),
    UNIQUE KEY uq_attendance_student_session (student_id, session_id),

    -- Optimization index 2: supports status filtering and grouping by session.
    INDEX idx_attendance_status_session (attendance_status, session_id),
    INDEX idx_attendance_session_status (session_id, attendance_status)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS payments (
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    subscription_id INT NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    payment_date DATE NOT NULL,
    payment_method ENUM('Cash', 'UPI', 'Card', 'Bank Transfer') NOT NULL,
    payment_status ENUM('Paid', 'Pending', 'Failed') NOT NULL DEFAULT 'Pending',
    CONSTRAINT fk_payment_subscription FOREIGN KEY (subscription_id)
        REFERENCES subscriptions(subscription_id),
    CHECK (amount > 0),

    -- Optimization index 3: supports Paid-payment filtering and SUM(amount).
    INDEX idx_payment_status_amount (payment_status, amount),
    INDEX idx_payment_date (payment_date)
) ENGINE=InnoDB;

-- Relationships summary:
-- students       1 ---- many subscriptions
-- mess_plans     1 ---- many subscriptions
-- meal_types     1 ---- many meal_sessions
-- meal_sessions  many ---- many menu_items (through session_menu_items)
-- students       1 ---- many attendance records
-- meal_sessions  1 ---- many attendance records
-- subscriptions  1 ---- many payments

-- ============================================================
-- 2. SAMPLE DATA
-- INSERT IGNORE prevents duplicate sample rows when this file
-- is run again. These sample IDs assume a fresh database.
-- ============================================================

INSERT IGNORE INTO students
(student_id, student_name, email, phone, gender, department, admission_date)
VALUES
(1, 'Rahul Sharma', 'rahul@gmail.com', '9876543210', 'Male', 'Computer', '2025-07-01'),
(2, 'Priya Patel', 'priya@gmail.com', '9876543211', 'Female', 'IT', '2025-07-05'),
(3, 'Amit Shah', 'amit@gmail.com', '9876543212', 'Male', 'Mechanical', '2025-07-10'),
(4, 'Neha Joshi', 'neha@gmail.com', '9876543213', 'Female', 'Computer', '2025-07-15'),
(5, 'Karan Mehta', 'karan@gmail.com', '9876543214', 'Male', 'Civil', '2025-07-20');

INSERT IGNORE INTO mess_plans
(plan_id, plan_name, duration_days, price)
VALUES
(1, 'Monthly Plan', 30, 3000.00),
(2, 'Weekly Plan', 7, 800.00),
(3, 'Quarterly Plan', 90, 8500.00);

INSERT IGNORE INTO subscriptions
(subscription_id, student_id, plan_id, start_date, end_date, status)
VALUES
(1, 1, 1, '2026-12-01', '2026-12-30', 'Active'),
(2, 2, 1, '2026-12-01', '2026-12-30', 'Active'),
(3, 3, 2, '2026-12-10', '2026-12-16', 'Expired'),
(4, 4, 3, '2026-11-01', '2027-01-29', 'Active'),
(5, 5, 1, '2026-12-05', '2027-01-03', 'Active');

INSERT IGNORE INTO meal_types
(meal_type_id, meal_name, start_time, end_time)
VALUES
(1, 'Breakfast', '07:00:00', '09:00:00'),
(2, 'Lunch', '12:00:00', '14:00:00'),
(3, 'Dinner', '19:00:00', '21:00:00');

INSERT IGNORE INTO meal_sessions
(session_id, session_date, meal_type_id)
VALUES
(1, '2026-12-22', 1),
(2, '2026-12-22', 2),
(3, '2026-12-22', 3),
(4, '2026-12-23', 1),
(5, '2026-12-23', 2),
(6, '2026-12-23', 3);

INSERT IGNORE INTO menu_items
(item_id, item_name, category, price)
VALUES
(1, 'Poha', 'Breakfast', 30.00),
(2, 'Tea', 'Beverage', 10.00),
(3, 'Gujarati Thali', 'Lunch', 80.00),
(4, 'Dal Rice', 'Dinner', 60.00),
(5, 'Chapati', 'Main Course', 10.00),
(6, 'Idli', 'Breakfast', 35.00),
(7, 'Paneer Sabzi', 'Main Course', 70.00);

INSERT IGNORE INTO session_menu_items (session_id, item_id)
VALUES
(1, 1), (1, 2),
(2, 3), (2, 5),
(3, 4), (3, 5),
(4, 6), (4, 2),
(5, 3), (5, 7),
(6, 4), (6, 5);

INSERT IGNORE INTO attendance
(attendance_id, student_id, session_id, attendance_status)
VALUES
(1, 1, 1, 'Present'),
(2, 2, 1, 'Present'),
(3, 3, 1, 'Absent'),
(4, 4, 1, 'Present'),
(5, 5, 1, 'Absent'),
(6, 1, 2, 'Present'),
(7, 2, 2, 'Absent'),
(8, 3, 2, 'Absent'),
(9, 4, 2, 'Present'),
(10, 5, 2, 'Present'),
(11, 1, 3, 'Present'),
(12, 2, 3, 'Present'),
(13, 4, 3, 'Absent'),
(14, 5, 3, 'Present'),
(15, 1, 4, 'Present'),
(16, 2, 4, 'Present');

INSERT IGNORE INTO payments
(payment_id, subscription_id, amount, payment_date, payment_method, payment_status)
VALUES
(1, 1, 3000.00, '2026-12-01', 'UPI', 'Paid'),
(2, 2, 3000.00, '2026-12-01', 'Cash', 'Paid'),
(3, 3, 800.00, '2026-12-10', 'UPI', 'Paid'),
(4, 4, 8500.00, '2026-11-01', 'Card', 'Paid'),
(5, 5, 3000.00, '2026-12-05', 'UPI', 'Pending'),
(6, 1, 500.00, '2026-12-15', 'Cash', 'Pending');

-- ============================================================
-- 3. FIFTEEN BUSINESS QUERIES
-- Run each query separately or select the whole query section.
-- ============================================================

-- Query 1: Display all students.
SELECT * FROM students;

-- Query 2: Find students with active subscriptions.
SELECT s.student_name, mp.plan_name, sub.start_date, sub.end_date
FROM subscriptions AS sub
JOIN students AS s ON s.student_id = sub.student_id
JOIN mess_plans AS mp ON mp.plan_id = sub.plan_id
WHERE sub.status = 'Active';

-- Query 3: Find students subscribed to the Monthly Plan.
SELECT s.student_name, mp.plan_name, mp.price
FROM students AS s
JOIN subscriptions AS sub ON sub.student_id = s.student_id
JOIN mess_plans AS mp ON mp.plan_id = sub.plan_id
WHERE mp.plan_name = 'Monthly Plan';

-- Query 4: Display the menu for a particular date.
SELECT ms.session_date, mt.meal_name, mi.item_name
FROM meal_sessions AS ms
JOIN meal_types AS mt ON mt.meal_type_id = ms.meal_type_id
JOIN session_menu_items AS smi ON smi.session_id = ms.session_id
JOIN menu_items AS mi ON mi.item_id = smi.item_id
WHERE ms.session_date = '2026-12-22'
ORDER BY mt.meal_type_id, mi.item_name;

-- Query 5: Display attendance history for student 1.
SELECT s.student_name, ms.session_date, mt.meal_name, a.attendance_status
FROM attendance AS a
JOIN students AS s ON s.student_id = a.student_id
JOIN meal_sessions AS ms ON ms.session_id = a.session_id
JOIN meal_types AS mt ON mt.meal_type_id = ms.meal_type_id
WHERE s.student_id = 1
ORDER BY ms.session_date, mt.meal_type_id;

-- Query 6: Find all absent students and their meal sessions.
SELECT s.student_name, ms.session_date, mt.meal_name
FROM attendance AS a
JOIN students AS s ON s.student_id = a.student_id
JOIN meal_sessions AS ms ON ms.session_id = a.session_id
JOIN meal_types AS mt ON mt.meal_type_id = ms.meal_type_id
WHERE a.attendance_status = 'Absent';

-- Query 7: Calculate total revenue from successful payments.
SELECT COALESCE(SUM(amount), 0) AS total_revenue
FROM payments
WHERE payment_status = 'Paid';

-- Query 8: List pending payments with student details.
SELECT s.student_name, p.amount, p.payment_date, p.payment_method
FROM payments AS p
JOIN subscriptions AS sub ON sub.subscription_id = p.subscription_id
JOIN students AS s ON s.student_id = sub.student_id
WHERE p.payment_status = 'Pending';

-- Query 9: Count students present in each meal session.
SELECT ms.session_date, mt.meal_name,
       COUNT(a.attendance_id) AS total_present
FROM meal_sessions AS ms
JOIN meal_types AS mt ON mt.meal_type_id = ms.meal_type_id
LEFT JOIN attendance AS a
    ON a.session_id = ms.session_id
   AND a.attendance_status = 'Present'
GROUP BY ms.session_id, ms.session_date, mt.meal_name
ORDER BY ms.session_date, mt.meal_type_id;

-- Query 10: Count total meals consumed by each student.
SELECT s.student_id, s.student_name,
       COUNT(a.attendance_id) AS meals_consumed
FROM students AS s
LEFT JOIN attendance AS a
    ON a.student_id = s.student_id
   AND a.attendance_status = 'Present'
GROUP BY s.student_id, s.student_name
ORDER BY meals_consumed DESC;

-- Query 11: Count active subscribers for each mess plan.
SELECT mp.plan_name,
       COUNT(sub.subscription_id) AS total_active_subscribers
FROM mess_plans AS mp
LEFT JOIN subscriptions AS sub
    ON sub.plan_id = mp.plan_id
   AND sub.status = 'Active'
GROUP BY mp.plan_id, mp.plan_name;

-- Query 12: Find students who have no attendance records.
SELECT s.student_id, s.student_name
FROM students AS s
WHERE NOT EXISTS (
    SELECT 1
    FROM attendance AS a
    WHERE a.student_id = s.student_id
);

-- Query 13: Generate a daily attendance report for every meal session.
SELECT ms.session_date, mt.meal_name,
       COUNT(a.attendance_id) AS total_marked,
       COALESCE(SUM(a.attendance_status = 'Present'), 0) AS present_students,
       COALESCE(SUM(a.attendance_status = 'Absent'), 0) AS absent_students
FROM meal_sessions AS ms
JOIN meal_types AS mt ON mt.meal_type_id = ms.meal_type_id
LEFT JOIN attendance AS a ON a.session_id = ms.session_id
GROUP BY ms.session_id, ms.session_date, mt.meal_name
ORDER BY ms.session_date, mt.meal_type_id;

-- Query 14: Calculate revenue collected by each payment method.
SELECT payment_method, SUM(amount) AS total_collected
FROM payments
WHERE payment_status = 'Paid'
GROUP BY payment_method;

-- Query 15: Find active subscriptions expiring in the next 7 days.
SELECT s.student_name, mp.plan_name, sub.end_date
FROM subscriptions AS sub
JOIN students AS s ON s.student_id = sub.student_id
JOIN mess_plans AS mp ON mp.plan_id = sub.plan_id
WHERE sub.status = 'Active'
  AND sub.end_date BETWEEN CURDATE()
                       AND DATE_ADD(CURDATE(), INTERVAL 7 DAY)
ORDER BY sub.end_date;

-- ============================================================
-- 4. QUERY OPTIMIZATION: THREE INDEXED QUERIES + EXPLAIN
-- The supporting indexes are defined in the CREATE TABLE section.
-- Run EXPLAIN and compare the 'key', 'rows', and 'Extra' columns.
-- ============================================================

-- Optimization 1: Payment revenue.
-- Index: idx_payment_status_amount (payment_status, amount)
EXPLAIN
SELECT SUM(amount) AS total_revenue
FROM payments
WHERE payment_status = 'Paid';

-- Optimization 2: Count present students per session.
-- Index: idx_attendance_status_session (attendance_status, session_id)
EXPLAIN
SELECT session_id, COUNT(*) AS total_present
FROM attendance
WHERE attendance_status = 'Present'
GROUP BY session_id;

-- Optimization 3: Find subscriptions expiring in a date range.
-- Index: idx_subscription_status_enddate (status, end_date)
EXPLAIN
SELECT subscription_id, student_id, plan_id, end_date
FROM subscriptions
WHERE status = 'Active'
  AND end_date BETWEEN CURDATE()
                   AND DATE_ADD(CURDATE(), INTERVAL 7 DAY);

-- Optional: inspect indexes created on the tables.
SHOW INDEX FROM payments;
SHOW INDEX FROM attendance;
SHOW INDEX FROM subscriptions;

-- ============================================================
-- 5. FINDINGS AND CONCLUSION (PROJECT NOTES)
-- Findings:
-- 1. Created 9 related tables for mess operations.
-- 2. Implemented primary keys, foreign keys and constraints.
-- 3. Added sample students, plans, subscriptions, menus,
--    attendance and payment transactions.
-- 4. Wrote 15 business queries using JOIN, GROUP BY,
--    aggregate functions and subqueries.
-- 5. Added indexes and EXPLAIN statements for 3 optimizations.
--
-- Conclusion:
-- This database organizes student registrations, mess plans,
-- meal schedules, menus, attendance and payments. Relational
-- constraints help maintain data integrity, while suitable
-- indexes can improve query performance as data grows.
-- ============================================================
