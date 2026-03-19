from dataclasses import dataclass
from enum import Enum


class TileType(Enum):
    """
    Перечисление типов тайлов на карте.

    Определяет возможные виды клеток в игровом мире:
    - FLOOR: проходимый пол.
    - WALL: стена, непроходимая.
    - CLOSED_DOOR: закрытая дверь, блокирует проход.
    - OPEN_DOOR: открытая дверь, проходима.

    Пример использования:
        >>> tile = Tile(type=TileType.WALL)
        >>> if tile.type == TileType.WALL:
        ...     print("Проход заблокирован")
    """
    NONE = 0
    FLOOR = 1
    WALL = 2
    CLOSED_DOOR = 3
    OPEN_DOOR = 4


@dataclass(frozen=True)
class Tile:
    """
    Представляет тайл (клетку) на игровой карте.

    Класс описывает один элемент сетки игры, такой как пол, стена или дверь.
    Содержит логику определения проходимости и управления состоянием дверей.

    Атрибуты:
        type (TileType): Тип тайла. По умолчанию — TileType.FLOOR.

    Пример использования:
        >>> tile = Tile(type=TileType.CLOSED_DOOR)
        >>> tile.is_blocking
        True
        >>> new_tile = tile.open_door()
        >>> new_tile.type
        <TileType.OPEN_DOOR: ...>
        >>> new_tile.is_blocking
        False
    """

    type: TileType = TileType.NONE

    @property
    def is_blocking(self) -> bool:
        """
        Возвращает True, если тайл блокирует проход.

        К непроходимым тайлам относятся стены и закрытые двери.

        :return: True, если тайл является стеной или закрытой дверью, иначе False.
        """
        return self.type in (TileType.WALL, TileType.CLOSED_DOOR, TileType.NONE)

    @property
    def is_closed_door(self) -> bool:
        """
        Возвращает True, если тайл представляет собой закрытую дверь.

        :return: True, если тип тайла — CLOSED_DOOR, иначе False.
        """
        return self.type == TileType.CLOSED_DOOR

    def open_door(self) -> "Tile":
        """
        Возвращает новый тайл с открытой дверью.

        Если текущий тайл — закрытая дверь, создаётся новый тайл с типом OPEN_DOOR.
        В противном случае возвращается текущий тайл без изменений.

        :return: Новый экземпляр Tile с обновлённым состоянием.
        """
        if self.is_closed_door:
            return Tile(type=TileType.OPEN_DOOR)
        return self