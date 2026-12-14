Examen LP2 - API REST con FastAPI
=================================

URL pública de la API:
https://examen-lp2-api.onrender.com

Documentación Swagger:
https://examen-lp2-api.onrender.com/docs

Repositorio GitHub:
https://github.com/salvatore-10/examen-lp2-api

Usuarios de prueba:
- alumno1 / password1
- alumno2 / password2

Endpoints:
- POST /login (no requiere token)
- POST /multiplica (requiere token)
- GET /credenciales (requiere token)

Notas importantes para las pruebas:
1. La API está desplegada en Render (plan gratuito). Si el servicio ha estado inactivo,
   la primera petición puede tardar entre 30 y 50 segundos en responder mientras
   Render "despierta" el servidor. No es un error; solo hay que esperar y reintentar.

2. El archivo requests.http incluye un token de ejemplo con expiración de 7 días.
   Si dicho token ha expirado, ejecute primero POST /login para obtener uno nuevo
   y reemplácelo en el header Authorization: Bearer <TOKEN>.

3. En Swagger (/docs), haga clic en el botón "Authorize", pegue el token (sin la
   palabra Bearer) y luego pruebe los endpoints protegidos. El botón Authorize
   funciona correctamente gracias a que la API usa HTTPBearer.

4. La base de datos está alojada remotamente en filess.io (MariaDB). El archivo
   script.sql contiene la creación de la tabla users y la inserción de los dos
   usuarios de prueba.

5. Para pruebas locales sin depender de Render, puede ejecutar la API localmente
   (ver instrucciones abajo).

Ejecución local (opcional):
1. Crear entorno virtual: python3 -m venv venv
2. Activar: source venv/bin/activate
3. Instalar dependencias: pip install -r requirements.txt
4. Configurar .env con DATABASE_URL, SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES
5. Ejecutar: uvicorn main:app --reload
