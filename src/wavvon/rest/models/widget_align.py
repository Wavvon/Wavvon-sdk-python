from enum import StrEnum


class WidgetAlign(StrEnum):
    CENTER = "center"
    LEFT = "left"

    def __str__(self) -> str:
        return str(self.value)
