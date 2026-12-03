import logging

import requests

logger = logging.getLogger(__name__)


class PostsService:
    url = "https://jsonplaceholder.typicode.com/posts"

    def _solicitar(self, metodo, url, **opciones):
        logger.info("%s %s", metodo, url)
        respuesta = requests.request(metodo, url, timeout=15, **opciones)
        logger.info("Respuesta HTTP %s", respuesta.status_code)
        return respuesta

    def obtener_post_por_id(self, post_id):
        return self._solicitar("GET", f"{self.url}/{post_id}")

    def crear_post(self, datos):
        return self._solicitar("POST", self.url, json=datos)

    def eliminar_post(self, post_id):
        return self._solicitar("DELETE", f"{self.url}/{post_id}")
