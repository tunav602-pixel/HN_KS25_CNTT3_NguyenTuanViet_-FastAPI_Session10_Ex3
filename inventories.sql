CREATE DATABASE IF NOT EXISTS warehouse;

USE warehouse;

CREATE TABLE IF NOT EXISTS inventories(
    id INT AUTO_INCREMENT PRIMARY KEY,
    warehouse_code VARCHAR(50) UNIQUE NOT NULL,
    location VARCHAR(100) NOT NULL
);

-- Dữ liệu mẫu (Bỏ cột id đi)
INSERT INTO inventories(warehouse_code, location) 
VALUES 
('WH-HN-01', 'Nhà'),
('WH-HN-02', 'Cỏ');

-- Xem lại kết quả
SELECT * FROM inventories;
