SET NAMES utf8mb4;

CREATE TABLE IF NOT EXISTS student_record (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(255) NOT NULL,
    group_code VARCHAR(64) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO student_record (full_name, group_code)
VALUES ('Каміла', '6.F2.25-pi-c2');

