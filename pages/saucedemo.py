import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

logger = logging.getLogger(__name__)


class Page:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def visible(self, by, selector):
        return self.wait.until(EC.visibility_of_element_located((by, selector)))

    def click(self, by, selector):
        self.wait.until(EC.element_to_be_clickable((by, selector))).click()


class LoginPage(Page):
    def abrir(self):
        self.driver.get("https://www.saucedemo.com/")

    def iniciar_sesion(self, usuario, clave):
        logger.info("Iniciar sesión en SauceDemo con %s", usuario)
        self.visible(By.ID, "user-name").send_keys(usuario)
        self.visible(By.ID, "password").send_keys(clave)
        self.click(By.ID, "login-button")

    def mensaje_error(self):
        return self.visible(By.CSS_SELECTOR, '[data-test="error"]').text


class InventoryPage(Page):
    def titulo(self):
        self.wait.until(EC.url_contains("/inventory.html"))
        return self.visible(By.CLASS_NAME, "title").text

    def productos(self):
        return self.wait.until(
            EC.visibility_of_all_elements_located((By.CLASS_NAME, "inventory_item"))
        )

    def primer_producto(self):
        producto = self.productos()[0]
        return (
            producto.find_element(By.CLASS_NAME, "inventory_item_name").text,
            producto.find_element(By.CLASS_NAME, "inventory_item_price").text,
        )

    def menu_visible(self):
        return self.visible(By.ID, "react-burger-menu-btn").is_displayed()

    def filtro_visible(self):
        return self.visible(By.CLASS_NAME, "product_sort_container").is_displayed()

    def agregar_primer_producto(self):
        logger.info("Agregar el primer producto al carrito")
        self.click(By.CSS_SELECTOR, ".inventory_item button[data-test^='add-to-cart-']")

    def cantidad_carrito(self):
        return self.visible(By.CLASS_NAME, "shopping_cart_badge").text

    def abrir_carrito(self):
        self.click(By.CLASS_NAME, "shopping_cart_link")


class CartPage(Page):
    def producto(self):
        return self.visible(By.CLASS_NAME, "inventory_item_name").text

    def quitar_producto(self):
        logger.info("Quitar producto del carrito")
        self.click(By.CSS_SELECTOR, ".cart_item button[data-test^='remove-']")
        self.wait.until(EC.invisibility_of_element_located((By.CLASS_NAME, "cart_item")))

    def cantidad_productos(self):
        return len(self.driver.find_elements(By.CLASS_NAME, "cart_item"))

    def iniciar_checkout(self):
        logger.info("Iniciar checkout")
        self.click(By.ID, "checkout")


class CheckoutPage(Page):
    def completar_datos(self, nombre, apellido, codigo_postal):
        self.visible(By.ID, "first-name").send_keys(nombre)
        self.visible(By.ID, "last-name").send_keys(apellido)
        self.visible(By.ID, "postal-code").send_keys(codigo_postal)
        self.click(By.ID, "continue")


class CheckoutOverview(Page):
    def producto(self):
        return self.visible(By.CLASS_NAME, "inventory_item_name").text

    def finalizar_compra(self):
        logger.info("Finalizar compra")
        self.click(By.ID, "finish")


class CheckoutCompletePage(Page):
    def confirmacion(self):
        return self.visible(By.CLASS_NAME, "complete-header").text
