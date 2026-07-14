# Aplicación Hola Mundo con Docker Compose (Python/Flask + MySQL)

Aplicación web sencilla en **Python (Flask)** que se conecta a una base de datos **MySQL**, ambas orquestadas con **Docker Compose**.

## Estructura del proyecto

```
.
├── docker-compose.yml     # Definición de los servicios (app + db)
├── init.sql                # Script de inicialización de la BD
├── src/                     # Código fuente de la app Hola Mundo
│   ├── app.py               # Aplicación Flask
│   ├── requirements.txt     # Dependencias Python
│   └── Dockerfile           # Imagen del servicio de aplicación
└── README.md
```

## Servicios

- **app**: servidor Flask (Python), escucha en el puerto `5000`.
- **db**: servidor MySQL 8.0, escucha en el puerto `3306`, con datos precargados vía `init.sql`.

## Cómo ejecutar

1. Tener Docker y Docker Compose instalados.
2. Clonar este repositorio.
3. Ejecutar:

```bash
docker compose up --build
```

4. Abrir en el navegador:
   - `http://localhost:5000/` → mensaje "Hola Mundo"
   - `http://localhost:5000/db` → consulta a la base de datos MySQL (muestra registros de la tabla `saludos`)
   - `http://localhost:5000/health` → verificación de estado

5. Para detener los contenedores:

```bash
docker compose down
```

Para eliminar también el volumen de datos de MySQL:

```bash
docker compose down -v
```

## Variables de entorno (definidas en docker-compose.yml)

| Variable      | Valor por defecto |
|---------------|--------------------|
| DB_HOST       | db                 |
| DB_PORT       | 3306               |
| DB_USER       | app_user           |
| DB_PASSWORD   | app_password       |
| DB_NAME       | hola_mundo_db      |

## Autor

Jhostin - ITLA, Tecnología en Desarrollo de Software
