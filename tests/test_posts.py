import pytest

from utils.posts_service import PostsService


@pytest.fixture
def posts_service():
    return PostsService()


def test_obtener_post(posts_service):
    respuesta = posts_service.obtener_post_por_id(1)

    assert respuesta.status_code == 200
    datos = respuesta.json()
    assert datos["id"] == 1
    assert datos["userId"] == 1
    assert isinstance(datos["title"], str) and datos["title"]
    assert isinstance(datos["body"], str) and datos["body"]


def test_obtener_post_inexistente(posts_service):
    respuesta = posts_service.obtener_post_por_id(999999)

    assert respuesta.status_code == 404
    assert respuesta.json() == {}


def test_crear_post(posts_service):
    datos = {"title": "Mi primer post", "body": "Prueba de automatización", "userId": 1}
    respuesta = posts_service.crear_post(datos)

    assert respuesta.status_code == 201
    creado = respuesta.json()
    assert isinstance(creado["id"], int) and creado["id"] > 0
    assert {campo: creado[campo] for campo in datos} == datos


def test_eliminar_post(posts_service):
    respuesta = posts_service.eliminar_post(1)

    assert respuesta.status_code == 200
    assert respuesta.json() == {}
