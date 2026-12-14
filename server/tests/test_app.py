from app import create_response, health, ping, version


def test_health():
    assert health() == {"status": "ok"}


def test_create_response():
    assert create_response("hi") == {"data": "hi", "status": 200}
    assert create_response("err", 500) == {"data": "err", "status": 500}


def test_ping():
    assert ping() == "pong"


def test_version():
    assert version() == "1.0.0"
