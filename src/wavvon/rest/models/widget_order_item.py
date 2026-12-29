from enum import StrEnum


class WidgetOrderItem(StrEnum):
    BUTTON = "button"
    HEADER = "header"
    WHO = "who"

    def __str__(self) -> str:
        return str(self.value)
