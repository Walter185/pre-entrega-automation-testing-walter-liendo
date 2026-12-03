# Trabajo Final Integrador de Automatización QA

El proyecto amplía la pre-entrega de SauceDemo y cubre la consigna de la Clase 15. Usa Python, Pytest, Selenium WebDriver, Requests y pytest-html. El historial del desarrollo se conserva en Git.

## Casos automatizados

| Suite | Cobertura |
| --- | --- |
| SauceDemo | Login válido, contraseña incorrecta, usuario bloqueado, catálogo, alta y baja de producto en el carrito y compra completa |
| JSONPlaceholder | GET de un post existente, GET de un post inexistente, POST de creación y DELETE |

Los dos casos de login rechazado usan parametrización de Pytest y datos de `data/usuarios.json`. JSONPlaceholder simula la creación y eliminación de registros. Cada prueba de API se ejecuta de forma independiente.

## Estructura

- `pages/` contiene las clases Page Object de SauceDemo.
- `tests/` contiene las aserciones de UI y API.
- `data/` contiene las credenciales públicas de demostración y los datos ficticios de checkout.
- `utils/posts_service.py` encapsula las operaciones HTTP.
- `conftest.py` administra el navegador y adjunta capturas cuando una prueba falla.
- `pytest.ini` configura el reporte HTML y el log.

## Instalación y ejecución

Se necesita Python 3, Chrome instalado y acceso a SauceDemo y JSONPlaceholder. Por defecto, WebDriver Manager obtiene el controlador de Chrome. Si ya tenés un controlador compatible, podés indicar su ruta con la variable de entorno `CHROMEDRIVER`.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest
```

Para ejecutar solo la UI con Chrome visible o solo la API:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_saucedemo.py --headed
.\.venv\Scripts\python.exe -m pytest tests/test_posts.py
```

## Evidencias de ejecución

Abrí `reports/reporte.html` en el navegador. Cada fila muestra el caso, su resultado y su duración. Expandí una fila para ver el detalle y, si hubo un fallo con el navegador disponible, la captura adjunta. Las capturas también quedan en `reports/screenshots/` con fecha, hora y nombre del caso. Consultá `logs/suite.log` para ver los pasos de la UI y los métodos, URL y códigos de respuesta de la API. El reporte y el log se actualizan con cada ejecución.

## Autor

Walter Liendo
