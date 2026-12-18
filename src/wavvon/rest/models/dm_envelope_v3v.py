from enum import IntEnum


class DmEnvelopeV3V(IntEnum):
    VALUE_3 = 3

    def __str__(self) -> str:
        return str(self.value)
