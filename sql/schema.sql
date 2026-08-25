-- Cloud-Ready Ops
-- Database schema
-- Amazon RDS MySQL

USE cloudreadyops;

-- Original laboratory validation table

CREATE TABLE IF NOT EXISTS Empleados (
    id INT PRIMARY KEY,
    nombre VARCHAR(50)
);

-- Application users

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('user', 'admin') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- IT support tickets

CREATE TABLE IF NOT EXISTS tickets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    title VARCHAR(120) NOT NULL,
    description TEXT NOT NULL,
    category ENUM(
        'Network',
        'Web',
        'Database',
        'Access',
        'Other'
    ) NOT NULL,
    priority ENUM(
        'Low',
        'Medium',
        'High',
        'Critical'
    ) DEFAULT 'Medium',
    status ENUM(
        'Open',
        'In Progress',
        'Resolved'
    ) DEFAULT 'Open',
    resolution TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    FOREIGN KEY (user_id)
        REFERENCES users(id)
);