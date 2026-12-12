import json
from urllib.request import urlopen


BASE_URL = "https://jsonplaceholder.typicode.com"


def obtener_json(ruta):
    with urlopen(f"{BASE_URL}{ruta}", timeout=10) as respuesta:
        return respuesta.status, json.loads(respuesta.read())


def test_obtener_post_por_id():
    estado, post = obtener_json("/posts/1")

    assert estado == 200
    assert post["id"] == 1
    assert post["userId"] == 1
    assert post["title"]
    assert post["body"]


def test_listar_posts_filtrados_por_usuario():
    estado, posts = obtener_json("/posts?userId=1")

    assert estado == 200
    assert len(posts) > 0
    assert all(post["userId"] == 1 for post in posts)


def test_obtener_usuario_por_id():
    estado, usuario = obtener_json("/users/1")

    assert estado == 200
    assert usuario["id"] == 1
    assert usuario["name"]
    assert "@" in usuario["email"]