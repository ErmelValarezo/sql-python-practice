-- MySQL 8.0+ Relational Schema: IT Asset & Support Ticket Tracker
CREATE DATABASE IF NOT EXISTS it_assets_lab
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_0900_ai_ci;

USE it_assets_lab;

CREATE TABLE departments (
  department_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(80) NOT NULL UNIQUE
) ENGINE=InnoDB;

CREATE TABLE employees (
  employee_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  full_name VARCHAR(120) NOT NULL,
  email VARCHAR(150) NOT NULL UNIQUE,
  department_id INT UNSIGNED NOT NULL,
  active BOOLEAN NOT NULL DEFAULT TRUE,
  CONSTRAINT fk_employees_department
    FOREIGN KEY (department_id) REFERENCES departments(department_id)
    ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

CREATE TABLE assets (
  asset_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  asset_tag VARCHAR(40) NOT NULL UNIQUE,
  serial_number VARCHAR(80) NOT NULL UNIQUE,
  device_type ENUM('Laptop', 'Desktop', 'Monitor', 'Network') NOT NULL,
  status ENUM('In Use', 'In Stock', 'Repair', 'Retired') NOT NULL DEFAULT 'In Stock',
  assigned_to INT UNSIGNED NULL,
  CONSTRAINT fk_assets_employee
    FOREIGN KEY (assigned_to) REFERENCES employees(employee_id)
    ON UPDATE CASCADE ON DELETE SET NULL
) ENGINE=InnoDB;

CREATE TABLE support_tickets (
  ticket_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  asset_id INT UNSIGNED NOT NULL,
  reported_by INT UNSIGNED NOT NULL,
  priority ENUM('Low', 'Medium', 'High') NOT NULL DEFAULT 'Medium',
  status ENUM('Open', 'In Progress', 'Resolved') NOT NULL DEFAULT 'Open',
  summary VARCHAR(200) NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_tickets_asset
    FOREIGN KEY (asset_id) REFERENCES assets(asset_id)
    ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT fk_tickets_employee
    FOREIGN KEY (reported_by) REFERENCES employees(employee_id)
    ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

-- Indexes for common Help Desk filter columns
CREATE INDEX idx_assets_status ON assets(status);
CREATE INDEX idx_tickets_status_priority ON support_tickets(status, priority);