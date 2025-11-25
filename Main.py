from CDD import CDD

if __name__ == "__main__":
    """
    Точка входу в програму.
    Створює об'єкт кондиціонера і дозволяє користувачу керувати ним.
    """

    con = CDD(False, 0, 0, "VF34")

    put = int(input("Включіть кондиціонер (1): "))
    con.get_info()

    if put == 1:
        con.On()

    while con.get_work() == True:
        S = str(input("Установіть режим роботи: "))
        con.set_mode(S)

        con.set_temperature(20)
        con.inc_temperature()
        con.inc_temperature()
        con.set_fan_speed(5)

        con.get_info()

        put = int(input("Виключіть кондиціонер (0): "))
        if put == 0:
            con.Off()
