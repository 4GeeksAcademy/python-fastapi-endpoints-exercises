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


KIRA = {"name": "Kira", "kind": "dog", "age": 4}


@pytest.mark.it("POST /animals should answer 201 with the new animal and its id")
def test_create():
    data = ask(client(), "POST", "/animals", 201, json=KIRA).json()
    assert data == {"id": 5, **KIRA}, f"It returns {data}"


@pytest.mark.it("The new animal should be in the list")
def test_saved():
    http = client()
    ask(http, "POST", "/animals", 201, json=KIRA)
    names = [animal["name"] for animal in ask(http, "GET", "/animals", 200).json()]
    assert names == ["Toby", "Luna", "Pipo", "Kira"], f"After the POST, the list has {names}"


@pytest.mark.it("Each new animal should have a different id")
def test_two_animals():
    http = client()
    ids = [ask(http, "POST", "/animals", 201, json=KIRA).json()["id"] for _ in range(2)]
    assert ids == [5, 6], f"The ids of two new animals are {ids}"


@pytest.mark.it("In an empty list, the first id should be 1")
def test_empty_list():
    module = load_module()
    module.ANIMALS.clear()
    data = ask(client(module), "POST", "/animals", 201, json=KIRA).json()
    assert data["id"] == 1, f"With an empty list, the id is {data['id']}"


@pytest.mark.it("Data that isn't valid should answer 422 and save nothing")
@pytest.mark.parametrize(
    ("change", "reason"),
    [
        ({"name": ""}, "an empty name"),
        ({"kind": "dragon"}, "a kind that isn't dog, cat or rabbit"),
        ({"age": -4}, "a negative age"),
        ({"age": "old"}, "an age that isn't a number"),
        ({"age": None}, "an animal without age"),
    ],
)
def test_not_valid(change, reason):
    http = client()
    ask(http, "POST", "/animals", 422, f"It accepts {reason}", json={**KIRA, **change})
    assert len(ask(http, "GET", "/animals", 200).json()) == 3, "Something was saved with data that isn't valid"


@pytest.mark.it("The three fields should be necessary")
@pytest.mark.parametrize("field", ["name", "kind", "age"])
def test_missing_field(field):
    body = {key: value for key, value in KIRA.items() if key != field}
    ask(client(), "POST", "/animals", 422, f"It accepts an animal without '{field}'", json=body)
