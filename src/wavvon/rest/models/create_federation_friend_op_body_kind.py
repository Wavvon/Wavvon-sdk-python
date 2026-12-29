from enum import StrEnum


class CreateFederationFriendOpBodyKind(StrEnum):
    ACCEPT = "accept"
    REMOVE = "remove"
    REQUEST = "request"

    def __str__(self) -> str:
        return str(self.value)
