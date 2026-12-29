from enum import StrEnum


class WidgetInputButtonPlace(StrEnum):
    BELOW_COMPACT = "below_compact"
    BELOW_FULL = "below_full"
    HEADER = "header"

    def __str__(self) -> str:
        return str(self.value)
