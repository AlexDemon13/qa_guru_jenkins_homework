import allure


@allure.feature("Arithmetic")
@allure.title("Проверка сложения")
def test_addition():
    with allure.step("Проверяем результат сложения"):
        assert 2 + 2 == 4


@allure.feature("Arithmetic")
@allure.title("Проверка вычитания")
def test_subtraction():
    with allure.step("Проверяем результат вычитания"):
        assert 10 - 5 == 5


@allure.feature("Strings")
@allure.title("Проверка верхнего регистра")
def test_string():
    with allure.step("Преобразуем строку в верхний регистр"):
        assert "hello".upper() == "HELLO"


@allure.feature("Collections")
@allure.title("Проверка длины списка")
def test_list():
    with allure.step("Проверяем количество элементов"):
        assert len([1, 2, 3]) == 3


@allure.feature("Users")
@allure.title("Проверка статуса пользователя")
def test_user_status():
    with allure.step("Подготавливаем данные пользователя"):
        user = {
            "id": 1,
            "name": "Alexander",
            "is_active": True
        }

    with allure.step("Проверяем активность пользователя"):
        assert user["is_active"] is True