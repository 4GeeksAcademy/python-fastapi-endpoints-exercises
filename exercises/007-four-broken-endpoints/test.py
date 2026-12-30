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


NOA = {"name": "Noa", "people": 3, "phone": "555 0199"}


@pytest.mark.it("Message 1: an animal should be adopted with POST, and not with GET")
def test_adopt():
    http = client()
    ask(http, "GET", "/animals/1/adopt", 405, "A GET shouldn't change anything")
    data = ask(http, "POST", "/animals/1/adopt", 200).json()
    assert data == {"id": 1, "name": "Toby", "adopted": True}, f"POST /animals/1/adopt returns {data}"
    ask(http, "POST", "/animals/9/adopt", 404)


@pytest.mark.it("Message 2: a new visit should answer 201")
def test_create_visit():
    data = ask(client(), "POST", "/visits", 201, json=NOA).json()
    assert data == {"id": 3, "name": "Noa", "people": 3}, f"POST /visits returns {data}"


@pytest.mark.it("Message 3: a visit should have from 1 to 6 people")
@pytest.mark.parametrize("people", [-3, 0, 7, 200])
def test_people(people):
    http = client()
    ask(http, "PUT", "/visits/1", 422, f"PUT accepts {people} people", json={"people": people})
    ask(http, "POST", "/visits", 422, f"POST accepts {people} people", json={**NOA, "people": people})


@pytest.mark.it("The right numbers should still work: 1 and 6")
@pytest.mark.parametrize("people", [1, 6])
def test_right_people(people):
    data = ask(client(), "PUT", "/visits/1", 200, json={"people": people}).json()
    assert data == {"id": 1, "name": "Marta", "people": people}, f"PUT /visits/1 returns {data}"


@pytest.mark.it("Message 4: the list of visits shouldn't have phone numbers")
def test_no_phones():
    module = load_module()
    visits = ask(client(module), "GET", "/visits", 200).json()
    assert [visit["name"] for visit in visits] == ["Marta", "Iker"], "The two visits should be in the list"
    assert all(set(visit) == {"id", "name", "people"} for visit in visits), f"GET /visits returns {visits[0]}"
    assert module.VISITS[0].get("phone") == "555 0111", "Don't delete the phone from VISITS: only from the answer"
