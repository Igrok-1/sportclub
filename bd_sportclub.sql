-- ===== СОЗДАЕМ БАЗУ ДАННЫХ И ТАБЛИЦУ =====
CREATE DATABASE IF NOT EXISTS sport_club;
USE sport_club;

-- Создаем таблицу для заявок
CREATE TABLE applications (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    phone VARCHAR(50) NOT NULL,
    sport_type VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
-- ===== ПРОВЕРЯЕМ, ЧТО ВСЕ РАБОТАЕТ =====
SELECT * FROM applications;
