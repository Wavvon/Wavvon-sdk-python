from enum import StrEnum


class RecoveryPolicyFactorsItemKind(StrEnum):
    ADMIN = "admin"
    FRIEND = "friend"
    PASSKEY = "passkey"
    PHRASE = "phrase"
    TOTP = "totp"

    def __str__(self) -> str:
        return str(self.value)
