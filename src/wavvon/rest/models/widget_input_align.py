from enum import StrEnum


class WidgetInputAlign(StrEnum):
    CENTER = "center"
    LEFT = "left"

    def __str__(self) -> str:
        return str(self.value)
