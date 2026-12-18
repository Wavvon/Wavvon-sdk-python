from enum import StrEnum


class BanlistOverrideOverrideType(StrEnum):
    BLACKLIST = "blacklist"
    WHITELIST = "whitelist"

    def __str__(self) -> str:
        return str(self.value)
