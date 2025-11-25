from Conditioner import Conditioner

class CDD(Conditioner):
    """
    Клас кондиціонера типу CCD, що наслідує базовий Conditioner.
    """

    def __init__(self, Work, FanSpeed, Temperature, Model):
        """
        Ініціалізує CCD-кондиціонер, використовуючи конструктор базового класу.
        """
        super().__init__(Work, FanSpeed, Temperature, Model)

    def get_info(self):
        """Виводить повну інформацію про кондиціонер CCD."""
        print(f"Швидкість Обдувача: {self._fan_speed}, Температура: {self._temprature}, Модель: {self._model}")

    def On(self):
        """Увімкнути кондиціонер."""
        self._work = True
        print("Кондиціонер увімкнено")

    def Off(self):
        """Вимкнути кондиціонер."""
        self._work = False
        print("Кондиціонер вимкнено")

    def set_mode(self, Mode):
        """
        Встановлює режим роботи кондиціонера.

        Args:
            Mode (str): Новий режим (наприклад: 'Охолодження', 'Обігрів').
        """
        print(f"Режим встановлено на: {Mode}")

    def inc_temperature(self):
        """Збільшує температуру на 1 градус."""
        self._temprature += 1
    
    def dec_temperature(self):
        """Зменшує температуру на 1 градус."""
        self._temprature -= 1
