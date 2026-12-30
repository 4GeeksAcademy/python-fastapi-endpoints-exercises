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


ADA = {"volunteer": "Ada", "day": "saturday", "hours": 3, "phone": "555 0121"}
LEO = {"volunteer": "Leo", "day": "sunday", "hours": 2, "phone": "555 0122"}


def public(number, shift):
    """Return a shift as it should come out: with its id and without the phone."""
    return {"id": number, **{key: value for key, value in shift.items() if key != "phone"}}


def with_two_shifts():
    http = client()
    for shift in (ADA, LEO):
        ask(http, "POST", "/shifts", 201, json=shift)
    return http


@pytest.mark.it("At the beginning, GET /shifts should return an empty list")
def test_empty():
    assert ask(client(), "GET", "/shifts", 200).json() == []


@pytest.mark.it("POST /shifts should create the shift with its id, and without the phone in the answer")
def test_create():
    http = client()
    for number, shift in ((1, ADA), (2, LEO)):
        data = ask(http, "POST", "/shifts", 201, json=shift).json()
        assert data == public(number, shift), f"POST /shifts returns {data}"


@pytest.mark.it("POST /shifts should check the data: 422")
@pytest.mark.parametrize(
    ("change", "reason"),
    [
        ({"volunteer": ""}, "an empty name"),
        ({"day": "monday"}, "a day that isn't saturday or sunday"),
        ({"hours": 0}, "0 hours"),
        ({"hours": 9}, "9 hours"),
        ({"phone": ""}, "an empty phone"),
    ],
)
def test_not_valid(change, reason):
    http = client()
    ask(http, "POST", "/shifts", 422, f"It accepts {reason}", json={**ADA, **change})
    assert ask(http, "GET", "/shifts", 200).json() == [], "Something was saved with data that isn't valid"


@pytest.mark.it("GET /shifts should return all of them, without phones")
def test_list():
    data = ask(with_two_shifts(), "GET", "/shifts", 200).json()
    assert data == [public(1, ADA), public(2, LEO)], f"GET /shifts returns {data}"


@pytest.mark.it("GET /shifts?day=sunday should return only the ones of Sunday")
def test_filter():
    data = ask(with_two_shifts(), "GET", "/shifts?day=sunday", 200).json()
    assert data == [public(2, LEO)], f"GET /shifts?day=sunday returns {data}"


@pytest.mark.it("GET /shifts/{shift_id} should return one, without the phone")
def test_one():
    data = ask(with_two_shifts(), "GET", "/shifts/2", 200).json()
    assert data == public(2, LEO), f"GET /shifts/2 returns {data}"


@pytest.mark.it("PUT /shifts/{shift_id} should replace the shift and keep its id")
def test_replace():
    http = with_two_shifts()
    data = ask(http, "PUT", "/shifts/1", 200, json={**ADA, "hours": 4}).json()
    assert data == public(1, {**ADA, "hours": 4}), f"PUT /shifts/1 returns {data}"
    saved = ask(http, "GET", "/shifts/1", 200).json()
    assert saved["hours"] == 4, "After the PUT, GET /shifts/1 still has the old hours"
    ask(http, "PUT", "/shifts/1", 422, "PUT accepts 9 hours", json={**ADA, "hours": 9})


@pytest.mark.it("DELETE /shifts/{shift_id} should delete only that shift")
def test_delete():
    http = with_two_shifts()
    ask(http, "DELETE", "/shifts/1", 204)
    data = ask(http, "GET", "/shifts", 200).json()
    assert data == [public(2, LEO)], f"After DELETE /shifts/1, the list is {data}"


@pytest.mark.it("After a DELETE, a new shift shouldn't repeat an id")
def test_id_after_delete():
    http = with_two_shifts()
    ask(http, "DELETE", "/shifts/1", 204)
    data = ask(http, "POST", "/shifts", 201, json=ADA).json()
    assert data["id"] == 3, f"There is already a shift 2, and the new id is {data['id']}"


@pytest.mark.it("A shift that doesn't exist should answer 404 with its message")
@pytest.mark.parametrize("method", ["GET", "PUT", "DELETE"])
def test_missing(method):
    body = {"json": ADA} if method == "PUT" else {}
    response = ask(with_two_shifts(), method, "/shifts/99", 404, **body)
    assert response.json() == {"detail": "Shift not found"}, "The message should be: Shift not found"
