CREATE DATABASE leave_management1_db;

USE leave_management1_db;

CREATE TABLE employees (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    department VARCHAR(50),
    designation VARCHAR(50)
);

INSERT INTO employees VALUES
(1,'Hanvika','HY@gmail.com','IT','Developer'),
(2,'Ramya','RDP@gmail.com','HR','Manager'),
(3,'Prakash','KSP@gmail.com','Finance','Analyst');

CREATE TABLE leaves (
    id INT PRIMARY KEY,
    employee_id INT,
    leave_type VARCHAR(50),
    start_date DATE,
    end_date DATE,
    reason VARCHAR(100),
    status VARCHAR(20),

    FOREIGN KEY (employee_id)
    REFERENCES employees(id)
);

INSERT INTO leaves VALUES
(1,1,'Sick','2026-01-10','2026-01-12','Fever','Approved'),
(2,1,'Casual','2026-03-05','2026-03-06','Personal Work','Approved'),
(3,2,'Sick','2026-02-15','2026-02-16','Health Issue','Pending');

SELECT
    e.id,
    e.name,
    COUNT(l.id) AS total_leaves
FROM employees e
JOIN leaves l
ON e.id = l.employee_id
GROUP BY e.id,e.name
ORDER BY total_leaves DESC;

SELECT
    e.department,
    COUNT(l.id) AS leave_count
FROM employees e
JOIN leaves l
ON e.id = l.employee_id
GROUP BY e.department;

SELECT
    l.id,
    e.name,
    l.leave_type,
    l.start_date,
    l.end_date,
    l.status
FROM leaves l
JOIN employees e
ON l.employee_id = e.id
WHERE l.status = 'Pending';

SELECT
    MONTH(start_date) AS month_no,
    COUNT(*) AS total_leaves
FROM leaves
GROUP BY MONTH(start_date)
ORDER BY month_no;

SELECT
    e.id,
    e.name
FROM employees e
LEFT JOIN leaves l
ON e.id = l.employee_id
WHERE l.id IS NULL;

SELECT
    e.id,
    e.name,
    COUNT(l.id) AS leave_count,
    RANK() OVER(
        ORDER BY COUNT(l.id) DESC
    ) AS employee_rank
FROM employees e
LEFT JOIN leaves l
ON e.id = l.employee_id
GROUP BY e.id,e.name;