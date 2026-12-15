from enum import StrEnum


class ListNotificationsResponse200ItemKind(StrEnum):
    EVERYONE = "everyone"
    MENTION = "mention"
    REPLY = "reply"
    ROLE = "role"

    def __str__(self) -> str:
        return str(self.value)
