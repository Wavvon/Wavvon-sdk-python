from enum import StrEnum


class WidgetInputMode(StrEnum):
    COUNTS = "counts"
    NAMES = "names"
    VOICE = "voice"

    def __str__(self) -> str:
        return str(self.value)
