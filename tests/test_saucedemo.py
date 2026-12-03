import json
from pathlib import Path

import pytest

from pages.saucedemo import (
    CartPage,
    CheckoutCompletePage,
    CheckoutOverview,
    CheckoutPage,
    InventoryPage,
    LoginPage,
)

DATOS = json.loads(
    (Path(__file__).resolve().parents[1] / "data" / "usuarios.json").read_text(
        encoding="utf-8"
    )
)


@pytest.fixture
def login(driver):
    pagina = LoginPage(driver)
    pagina.abrir()
    return pagina


@pytest.fixture
def inventario(login, driver):
    login.iniciar_sesion(**DATOS["valido"])
    return InventoryPage(driver)


@pytest.fixture
def carrito_con_producto(inventario, driver):
    nombre, _ = inventario.primer_producto()
    inventario.agregar_primer_producto()
    assert inventario.cantidad_carrito() == "1"
    inventario.abrir_carrito()
    return CartPage(driver), nombre


def test_login_exitoso(inventario):
    assert inventario.titulo() == "Products"


@pytest.mark.parametrize("datos", DATOS["invalidos"], ids=lambda datos: datos["caso"])
def test_login_rechazado(login, datos):
    login.iniciar_sesion(datos["usuario"], datos["clave"])
    assert login.mensaje_error() == datos["mensaje"]


def test_catalogo(inventario):
    assert inventario.titulo() == "Products"
    nombre, precio = inventario.primer_producto()
    assert nombre
    assert precio.startswith("$")
    assert inventario.menu_visible()
    assert inventario.filtro_visible()


def test_carrito(carrito_con_producto):
    carrito, nombre = carrito_con_producto
    assert carrito.producto() == nombre


def test_quitar_producto(carrito_con_producto):
    carrito, _ = carrito_con_producto
    carrito.quitar_producto()
    assert carrito.cantidad_productos() == 0


def test_checkout(carrito_con_producto, driver):
    carrito, nombre = carrito_con_producto
    carrito.iniciar_checkout()
    CheckoutPage(driver).completar_datos(**DATOS["checkout"])
    resumen = CheckoutOverview(driver)
    assert resumen.producto() == nombre
    resumen.finalizar_compra()
    assert CheckoutCompletePage(driver).confirmacion() == "Thank you for your order!"
