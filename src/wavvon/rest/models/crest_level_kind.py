from enum import StrEnum


class CrestLevelKind(StrEnum):
    EDITOR = "editor"
    IMAGE = "image"

    def __str__(self) -> str:
        return str(self.value)
