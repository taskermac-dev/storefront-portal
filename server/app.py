def health():
    return {"status": "ok"}


def create_response(data, status=200):
    return {"data": data, "status": status}


def ping():
    return "pong"


def version():
    return "1.0.0"
