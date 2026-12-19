from app import welcome, add_numbers


def test_welcome():
    assert welcome() == "Welcome to our CI/CD Pipeline!"


def test_add_numbers():
    assert add_numbers(2, 3) == 5


def test_add_negative_numbers():
    assert add_numbers(-2, -3) == -5
