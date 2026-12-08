from enum import StrEnum


class WidgetMode(StrEnum):
    COUNTS = "counts"
    NAMES = "names"
    VOICE = "voice"

    def __str__(self) -> str:
        return str(self.value)
