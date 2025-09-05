def parse_number(value:str)-> float:
    """

    :param value:
    :return:
    """
    try:
        input_data = value.strip().replace(',','.')
        number =float(input_data)
        if number <=0:
            raise ValueError("Сторона должны быть положительным числом")
        elif number == 0:
            raise ValueError("Введён ноль")

        else:
            return number
    except:
        raise ValueError("Введено нечисловое значение стороны")

def rectangle_area(width:str,height:str) ->float:
    """

    :param width:
    :param height:
    :return:
    """
    w = parse_number(width)
    h = parse_number(height)
    return w * h