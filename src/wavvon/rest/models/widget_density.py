from enum import StrEnum


class WidgetDensity(StrEnum):
    COMPACT = "compact"
    NORMAL = "normal"
    ROOMY = "roomy"

    def __str__(self) -> str:
        return str(self.value)
