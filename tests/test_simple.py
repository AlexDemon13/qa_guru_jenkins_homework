def test_addition():
    assert 2 + 2 == 4


def test_subtraction():
    assert 10 - 5 == 5


def test_string():
    assert "hello".upper() == "HELLO"


def test_list():
    assert len([1, 2, 3]) == 3


def test_user_status():
    user = {
        "id": 1,
        "name": "Alexander",
        "is_active": True
    }

    assert user["is_active"] is True