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


KIRA = {"name": "Kira", "kind": "dog", "age": 4, "given_by_phone": "555 0199"}
FIELDS = {"id", "name", "kind", "age"}


@pytest.mark.it("GET /animals should return the four fields of each animal")
def test_list():
    animals = ask(client(), "GET", "/animals", 200).json()
    assert len(animals) == 2, "The two animals should be in the list"
    for animal in animals:
        assert set(animal) == FIELDS, f"GET /animals returns these fields: {sorted(animal)}"


@pytest.mark.it("GET /animals/{animal_id} should return the four fields")
def test_one():
    animal = ask(client(), "GET", "/animals/1", 200).json()
    assert animal == {"id": 1, "name": "Toby", "kind": "dog", "age": 7}, f"GET /animals/1 returns {animal}"


@pytest.mark.it("POST /animals should return the four fields")
def test_create():
    animal = ask(client(), "POST", "/animals", 201, json=KIRA).json()
    assert set(animal) == FIELDS, f"POST /animals returns these fields: {sorted(animal)}"


@pytest.mark.it("The program should still save the phone number")
def test_phone_is_saved():
    module = load_module()
    ask(client(module), "POST", "/animals", 201, json=KIRA)
    phones = [animal.get("given_by_phone") for animal in module.ANIMALS]
    assert phones == ["555 0101", "555 0102", "555 0199"], "Bruno needs the phone numbers: they should be in ANIMALS"


@pytest.mark.it("The phone number should still be necessary in the POST")
def test_phone_is_necessary():
    body = {key: value for key, value in KIRA.items() if key != "given_by_phone"}
    ask(client(), "POST", "/animals", 422, json=body)


@pytest.mark.it("The documentation should say which fields come out")
@pytest.mark.parametrize(
    ("path", "method", "code"),
    [("/animals", "get", "200"), ("/animals/{animal_id}", "get", "200"), ("/animals", "post", "201")],
)
def test_documentation(path, method, code):
    answer = load("app").openapi()["paths"][path][method]["responses"][code]
    message = f"Add response_model to {method.upper()} {path}, with AnimalOut"
    assert "AnimalOut" in str(answer), message
