-- Borrar la base de datos si existe para evitar conflictos y crearla limpia
DROP DATABASE IF EXISTS restaurante_db;
CREATE DATABASE restaurante_db;
USE restaurante_db;

-- 1. Tabla de Usuarios con roles controlados
CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(50) NOT NULL, -- Contraseña simple para fines académicos
    rol VARCHAR(20) NOT NULL CHECK (rol IN ('administrador', 'usuario'))
);

-- 2. Tabla de Platillos para el menú
CREATE TABLE platillos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    precio DECIMAL(10, 2) NOT NULL
);

-- 3. Inserción de usuarios con sus respectivos ROLES
-- Aquí definimos las credenciales reales en la base de datos
INSERT INTO usuarios (username, password, rol) VALUES 
('admin', '1234', 'administrador'),
('Majo', '1234', 'usuario');

