USE it_assets_lab;

-- 1. Sample seed data
INSERT INTO departments (name) VALUES
  ('IT Support'),
  ('Operations'),
  ('Finance');

INSERT INTO employees (full_name, email, department_id) VALUES
  ('Carlos Mendoza', 'cmendoza@example.internal', 1),
  ('Elena Rivas', 'erivas@example.internal', 2),
  ('Marco Salinas', 'msalinas@example.internal', 3);

INSERT INTO assets (asset_tag, serial_number, device_type, status, assigned_to) VALUES
  ('WS-001', 'SN-LT-88412', 'Laptop', 'In Use', 2),
  ('WS-002', 'SN-DT-55209', 'Desktop', 'In Use', 3),
  ('MON-014', 'SN-MN-99104', 'Monitor', 'In Stock', NULL);

INSERT INTO support_tickets (asset_id, reported_by, priority, status, summary) VALUES
  (1, 2, 'High', 'Open', 'Ethernet port link drops intermittently during VPN sync'),
  (2, 3, 'Low', 'Resolved', 'Mapped network printer after Windows update');

-- 2. Reporting view: open tickets with asset and department context
CREATE OR REPLACE VIEW vw_open_tickets AS
SELECT
  t.ticket_id,
  t.priority,
  t.status AS ticket_status,
  a.asset_tag,
  a.device_type,
  e.full_name AS reported_by,
  d.name AS department,
  t.summary,
  t.created_at
FROM support_tickets t
INNER JOIN assets a ON t.asset_id = a.asset_id
INNER JOIN employees e ON t.reported_by = e.employee_id
INNER JOIN departments d ON e.department_id = d.department_id
WHERE t.status <> 'Resolved';

-- 3. Operational queries
SELECT * FROM vw_open_tickets ORDER BY priority DESC, created_at ASC;

SELECT d.name AS department, COUNT(a.asset_id) AS assigned_assets
FROM departments d
LEFT JOIN employees e ON d.department_id = e.department_id
LEFT JOIN assets a ON e.employee_id = a.assigned_to
GROUP BY d.name
ORDER BY assigned_assets DESC;

-- 4. Least-privilege read-only user example (replace password before running)
-- CREATE USER 'it_reporter'@'localhost' IDENTIFIED BY 'CHANGE_ME_STRONG_PASSWORD';
-- GRANT SELECT ON it_assets_lab.vw_open_tickets TO 'it_reporter'@'localhost';
-- FLUSH PRIVILEGES;