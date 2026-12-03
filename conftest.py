import base64
import logging
import os
import re
from datetime import datetime

import pytest
from pytest_html import extras
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

logger = logging.getLogger(__name__)
DRIVER_KEY = pytest.StashKey()


def pytest_addoption(parser):
    parser.addoption("--headed", action="store_true", help="Mostrar Chrome")


@pytest.fixture
def driver(request):
    options = Options()
    options.add_argument("--window-size=1440,900")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    if not request.config.getoption("--headed"):
        options.add_argument("--headless")
    service = Service(os.environ.get("CHROMEDRIVER") or ChromeDriverManager().install())
    navegador = webdriver.Chrome(service=service, options=options)
    request.node.stash[DRIVER_KEY] = navegador
    try:
        yield navegador
    finally:
        navegador.quit()


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    reporte = yield
    if not reporte.failed or reporte.when not in ("setup", "call"):
        return reporte

    logger.error("Falló %s durante %s", item.nodeid, reporte.when)
    navegador = item.stash.get(DRIVER_KEY, None)
    if navegador is None:
        return reporte

    try:
        nombre = re.sub(r"[^a-zA-Z0-9_-]", "_", item.name)
        fecha = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        carpeta = item.config.rootpath / "reports" / "screenshots"
        carpeta.mkdir(parents=True, exist_ok=True)
        ruta = carpeta / f"{fecha}_{nombre}.png"
        captura = navegador.get_screenshot_as_png()
        ruta.write_bytes(captura)
        adjuntos = getattr(reporte, "extras", [])
        adjuntos.append(extras.png(base64.b64encode(captura).decode("ascii"), name="Captura"))
        reporte.extras = adjuntos
        logger.info("Captura guardada en %s", ruta)
    except (OSError, WebDriverException):
        logger.exception("No se pudo obtener la captura para %s", item.nodeid)
    return reporte
