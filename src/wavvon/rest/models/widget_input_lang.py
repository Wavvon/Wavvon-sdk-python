from enum import StrEnum


class WidgetInputLang(StrEnum):
    DE = "de"
    EN = "en"
    ES = "es"
    IT = "it"

    def __str__(self) -> str:
        return str(self.value)
