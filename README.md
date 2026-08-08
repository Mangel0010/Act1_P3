# Práctica 3.1: Script Python con requests (CRUD)

Este repositorio contiene la solución a la práctica **P3.1 - Script Python con requests (CRUD)** de la materia **Automatización de Infraestructura Digital I**.

## ¿En qué consiste?

La actividad consistió en desarrollar un script en Python (`crud_api.py`) utilizando la librería `requests` para interactuar con una API REST ([JSONPlaceholder](https://jsonplaceholder.typicode.com/)). 

El script realiza de manera automática las cuatro operaciones básicas de un CRUD:
* **GET**: Consulta y despliega los primeros 2 registros (`/posts?_limit=2`).
* **POST**: Simula la creación de un nuevo recurso.
* **PUT**: Actualiza los datos de un recurso existente (`/posts/1`).
* **DELETE**: Simula la eliminación de un recurso (`/posts/1`).

Además, cuenta con manejo defensivo de errores mediante bloques `try/except` para capturar fallas de conexión o tiempos de espera agotados (*timeouts*).
