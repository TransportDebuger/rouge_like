from dataclasses import dataclass

@dataclass(frozen=True)
class Position:
    """
    Представляет координаты точки на двумерной целочисленной сетке.

    Объекты класса неизменяемы и хэшируемы, что позволяет использовать их
    в множествах (set) и как ключи словарей (dict). Позиции сравниваются
    по значению координат.

    Пример использования:
        >>> pos = Position(x=3, y=4)
        >>> shifted = pos.moved(dx=1, dy=-1)
        >>> shifted
        Position(x=4, y=3)
        >>> pos == shifted
        False
    """
    x: int
    y: int
    
    def move(self, dx: int, dy: int) -> "Position":
        """
        Возвращает новую позицию, сдвинутую относительно текущей на заданные приращения.

        :param dx: изменение координаты по оси X.
        :param dy: изменение координаты по оси Y.
        :return: новая позиция после сдвига.
        """
        return Position(self.x + dx, self.y + dy)