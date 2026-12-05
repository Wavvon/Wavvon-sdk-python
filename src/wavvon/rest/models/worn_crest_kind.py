from enum import StrEnum


class WornCrestKind(StrEnum):
    EDITOR = "editor"
    IMAGE = "image"

    def __str__(self) -> str:
        return str(self.value)
