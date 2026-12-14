from helpers import slug, snake_case, title_case, to_lower, to_upper


def test_to_upper():
    assert to_upper("abc") == "ABC"


def test_to_lower():
    assert to_lower("ABC") == "abc"


def test_title_case():
    assert title_case("hello world") == "Hello World"


def test_snake_case():
    assert snake_case("hello world") == "hello_world"


def test_slug():
    assert slug("  Hello  ") == "hello"
