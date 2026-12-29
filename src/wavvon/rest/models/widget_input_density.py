from enum import StrEnum


class WidgetInputDensity(StrEnum):
    COMPACT = "compact"
    NORMAL = "normal"
    ROOMY = "roomy"

    def __str__(self) -> str:
        return str(self.value)
