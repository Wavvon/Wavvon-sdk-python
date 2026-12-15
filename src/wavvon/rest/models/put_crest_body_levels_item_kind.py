from enum import StrEnum


class PutCrestBodyLevelsItemKind(StrEnum):
    EDITOR = "editor"
    IMAGE = "image"

    def __str__(self) -> str:
        return str(self.value)
