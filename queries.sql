-- Run in DB Browser for SQLite against helpdesk.db
-- 1. Which devices need repair?
SELECT device_id, device_type, assigned_to FROM devices WHERE status = 'Repair' ORDER BY device_id;

-- 2. How many devices are recorded in each status?
SELECT status, COUNT(*) AS device_count FROM devices GROUP BY status ORDER BY status;

-- 3. Which active laptops are assigned to people?
SELECT device_id, assigned_to FROM devices WHERE device_type = 'Laptop' AND status = 'Active' ORDER BY device_id;
