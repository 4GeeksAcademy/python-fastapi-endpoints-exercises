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


@pytest.mark.it("The title of the program should be Refugio Canela")
def test_title():
    assert load("app").title == "Refugio Canela", 'Change the title: FastAPI(title="Refugio Canela")'


@pytest.mark.it("GET / should return the name and the city")
def test_shelter():
    data = ask(client(), "GET", "/", 200).json()
    assert data == {"name": "Refugio Canela", "city": "Segovia"}, f"GET / returns {data}"


@pytest.mark.it("GET /hours should return when it opens and when it closes")
def test_hours():
    data = ask(client(), "GET", "/hours", 200).json()
    assert data == {"opens": "10:00", "closes": "18:00"}, f"GET /hours returns {data}"
