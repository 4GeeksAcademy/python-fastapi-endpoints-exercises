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


@pytest.mark.it("GET /animals/{animal_id} should return the animal with that id")
@pytest.mark.parametrize(("number", "name"), [(1, "Toby"), (2, "Luna"), (4, "Pipo")])
def test_animal(number, name):
    data = ask(client(), "GET", f"/animals/{number}", 200).json()
    assert isinstance(data, dict) and data.get("name") == name, f"/animals/{number} should be {name}, and it's {data}"


@pytest.mark.it("An animal that doesn't exist should answer 404 with its message")
@pytest.mark.parametrize("number", [0, 3, 99])
def test_missing(number):
    response = ask(client(), "GET", f"/animals/{number}", 404)
    assert response.json() == {"detail": "Animal not found"}, "The message should be: Animal not found"


@pytest.mark.it("An id that isn't a number should answer 422")
def test_text():
    ask(client(), "GET", "/animals/luna", 422)
