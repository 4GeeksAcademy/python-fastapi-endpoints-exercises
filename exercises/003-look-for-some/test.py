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


def names(http, path):
    return [animal["name"] for animal in ask(http, "GET", path, 200).json()]


@pytest.mark.it("GET /animals without parameters should return all of them")
def test_all():
    assert names(client(), "/animals") == ["Toby", "Luna", "Pipo", "Nala", "Rocky"]


@pytest.mark.it("kind should filter the list")
@pytest.mark.parametrize(("kind", "expected"), [("dog", ["Toby", "Nala", "Rocky"]), ("cat", ["Luna"])])
def test_kind(kind, expected):
    found = names(client(), f"/animals?kind={kind}")
    assert found == expected, f"With kind={kind} it returns {found}"


@pytest.mark.it("A kind without animals should answer 200 with an empty list")
def test_nothing_found():
    assert names(client(), "/animals?kind=bird") == [], "An empty search isn't a mistake: return []"


@pytest.mark.it("limit should cut the list")
def test_limit():
    found = names(client(), "/animals?limit=2")
    assert found == ["Toby", "Luna"], f"With limit=2 it returns {found}"


@pytest.mark.it("The filter should go before the limit")
def test_both():
    found = names(client(), "/animals?kind=dog&limit=2")
    assert found == ["Toby", "Nala"], f"With kind=dog&limit=2 it returns {found}. First the filter, and then the limit"


@pytest.mark.it("limit should be 10 if it's missing")
def test_default_limit():
    module = load_module()
    module.ANIMALS.extend({"id": 100 + n, "name": f"Dog {n}", "kind": "dog", "age": 1} for n in range(20))
    total = len(names(client(module), "/animals"))
    assert total == 10, f"With 25 animals and without limit, it returns {total}"


@pytest.mark.it("limit should be a whole number")
def test_limit_text():
    ask(client(), "GET", "/animals?limit=many", 422)


@pytest.mark.it("Two requests should give the same result")
def test_the_list_does_not_change():
    http = client()
    names(http, "/animals?kind=dog&limit=1")
    assert len(names(http, "/animals")) == 5, "A GET never changes the data. Don't modify ANIMALS"
