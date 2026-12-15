from enum import StrEnum


class WidgetLang(StrEnum):
    DE = "de"
    EN = "en"
    ES = "es"
    IT = "it"

    def __str__(self) -> str:
        return str(self.value)
