CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL
);

INSERT INTO users (username, password_hash) VALUES
('alumno1', '$2b$12$/184twHFo4oOoRBeREQbwuVx5wDNViIFSSnAqBrYGY/vcGgaMr7de'),
('alumno2', '$2b$12$b2ytbWqDXrAoB/LCB7EbXuOGwtLO9wysqSuXLKonOyTfxjGSuPS.G');
