from datetime import datetime


def validar_data(data):

    try:
        datetime.strptime(data, "%d/%m/%Y")
        return True

    except ValueError:
        return False