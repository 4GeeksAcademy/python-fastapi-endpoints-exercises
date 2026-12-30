import importlib.util
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

HERE = Path(__file__).parent


def load_module():
    """Load the student's app.py again, with its data as it was at the beginning."""
    spec = importlib.util.spec_from_file_location("student_app", HERE / "app.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["student_app"] = module
    try:
        spec.loader.exec_module(module)
    except Exception as error:
        pytest.fail(f"app.py stops with {type(error).__name__}: {error}")
    return module


def load(name, module=None):
    """Load one name from the student's app.py."""
    module = module or load_module()
    assert hasattr(module, name), f"app.py needs something called {name}"
    return getattr(module, name)


def client(module=None):
    """Return a client that sends requests to the student's API, without a server."""
    return TestClient(load("app", module), raise_server_exceptions=False)


def ask(http, method, path, code, reason="", **body):
    """Send a request, check its status code and return the answer."""
    response = http.request(method, path, **body)
    got = response.status_code
    help_text = {
        404: "It says that this path or this data doesn't exist",
        405: "The path exists, but not with this method",
        422: f"The data isn't valid for your endpoint: {response.text[:200]}",
        500: "Your function has stopped with an error. Try it at /docs and read the terminal",
    }.get(got, "")
    message = f"{method} {path} should answer {code}, and it answers {got}. {reason or help_text}"
    assert got == code, message.strip()
    return response


TOBY = {"name": "Toby", "kind": "dog", "age": 8}


def ids(http):
    return [animal["id"] for animal in ask(http, "GET", "/animals", 200).json()]


@pytest.mark.it("PUT should answer 200 with the new data and the same id")
def test_put():
    data = ask(client(), "PUT", "/animals/1", 200, json=TOBY).json()
    assert data == {"id": 1, **TOBY}, f"PUT /animals/1 returns {data}"


@pytest.mark.it("PUT should save the change without moving the animal")
def test_put_is_saved():
    http = client()
    ask(http, "PUT", "/animals/1", 200, json=TOBY)
    assert ids(http) == [1, 2, 4], f"After the PUT, the ids are {ids(http)}. They shouldn't change"
    animal = ask(http, "GET", "/animals/1", 200).json()
    assert animal["age"] == 8, "After the PUT, GET /animals/1 still has the old age"


@pytest.mark.it("PUT should check the data: 422")
def test_put_not_valid():
    ask(client(), "PUT", "/animals/1", 422, "PUT needs the complete animal", json={"age": 8})
    ask(client(), "PUT", "/animals/1", 422, "PUT accepts a negative age", json={**TOBY, "age": -1})


@pytest.mark.it("PUT and DELETE should answer 404 if the animal doesn't exist")
def test_missing():
    http = client()
    ask(http, "PUT", "/animals/99", 404, json=TOBY)
    ask(http, "DELETE", "/animals/99", 404)
    assert ids(http) == [1, 2, 4], "A request with 404 shouldn't change the list"


@pytest.mark.it("DELETE should answer 204 without a body, and delete only that animal")
def test_delete():
    http = client()
    response = ask(http, "DELETE", "/animals/2", 204)
    assert response.content == b"", "With 204 there is no body: remove the return"
    assert ids(http) == [1, 4], f"After DELETE /animals/2, the ids are {ids(http)}"


@pytest.mark.it("The second DELETE of the same animal should answer 404")
def test_delete_twice():
    http = client()
    ask(http, "DELETE", "/animals/2", 204)
    ask(http, "DELETE", "/animals/2", 404)
