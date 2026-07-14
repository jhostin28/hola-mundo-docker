CREATE TABLE IF NOT EXISTS saludos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    mensaje VARCHAR(255) NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO saludos (mensaje) VALUES
    ('Hola Mundo desde MySQL'),
    ('Conexión exitosa entre Flask y MySQL'),
    ('Practica de Docker Compose - ITLA');
