class Conditioner:
    """
    Базовий клас кондиціонера.

    Атрибути:
        _work (bool): Працює кондиціонер чи ні.
        _fan_speed (int): Швидкість обдувача.
        _temprature (int): Температура.
        _model (str): Модель кондиціонера.
    """

    def __init__(self, Work, FanSpeed, Temperature, Model):
        """
        Ініціалізує об'єкт кондиціонера.

        Args:
            Work (bool): Початковий стан (увімкнений/вимкнений).
            FanSpeed (int): Швидкість вентилятора.
            Temperature (int): Температура.
            Model (str): Назва моделі.
        """
        self._work = Work
        self._fan_speed = FanSpeed
        self._temprature = Temperature
        self._model = Model

    def get_work(self):
        """Повертає стан кондиціонера (True або False)."""
        return self._work
    
    def set_work(self, Work):
        """Встановлює стан роботи кондиціонера."""
        self._work = Work

    def get_model(self):
        """Повертає модель кондиціонера."""
        return self._model
    
    def set_model(self, Model):
        """Встановлює модель кондиціонера."""
        self._model = Model

    def get_Info(self):
        """Виводить інформацію про вентилятор і температуру."""
        print(f"Швидкість Обдувача: {self._fan_speed}, Температура: {self._temprature}")
    
    def get_fan_speed(self):
        """Повертає швидкість вентилятора."""
        return self._fan_speed
    
    def get_temperature(self):
        """Повертає поточну температуру."""
        return self._temprature
    
    def set_fan_speed(self, FanSpeed):
        """Встановлює швидкість вентилятора."""
        self._fan_speed = FanSpeed

    def set_temperature(self, Temperature):
        """Встановлює нову температуру."""
        self._temprature = Temperature

