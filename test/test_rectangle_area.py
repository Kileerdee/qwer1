import pytest
from math_project1.app.geometry.rectangle_area import rectangle_area


def test_rectangle_area_lenght():
    width = "3"
    height = "5"
    expected_result = 15
    #Act
    actual_result = rectangle_area(width, height)
    #Assert
    assert actual_result == pytest.approx (expected_result)


def test_rectangle_area_string_data():
    width = "hello"
    height = "5.2"
    #Act
    with pytest.raises(ValueError) as exc_info:
        rectangle_area(width, height)
    #Assert
    assert str(exc_info.value) == "Введено не числовое значение стороны"

def test_rectangle_area_null():
    width = "0"
    height = "5.2"
    #Act
    with pytest.raises(ValueError) as exc_info:
        rectangle_area(width, height)
    #Assert
    assert str(exc_info.value) == "Введен нуль"


def test_rectangle_area_no():
    width = "-4"
    height = "2"
    #Act
    with pytest.raises(ValueError) as exc_info:
        rectangle_area(width, height)
    #Assert
    assert str(exc_info.value) == "Введено число меньше нуля"


def test_rectangle_area_another_null():
    width = "3"
    height = "0"
    #Act
    with pytest.raises(ValueError) as exc_info:
        rectangle_area(width, height)
    #Assert
    assert str(exc_info.value) == "Введён ноль"


def test_rectangle_area_null_lover_null():
    width = "-3"
    height = "hello"
    #Act
    with pytest.raises(ValueError) as exc_info:
        rectangle_area(width, height)
    #Assert
    assert str(exc_info.value) == "Введено не числовое значение стороны"


def test_rectangle_area_string_data():
    width = "-3"
    height = "-5"
    #Act
    with pytest.raises(ValueError) as exc_info:
        rectangle_area(width, height)
    #Assert
    assert str(exc_info.value) == "Введено число меньше нуля"
