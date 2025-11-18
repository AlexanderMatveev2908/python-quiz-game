from enum import Enum
from typing import Type


class ChoiceT(Enum):
    A = "a"
    B = "b"
    C = "c"
    D = "d"

    @classmethod
    def from_str(cls: Type["ChoiceT"], opt_user: str) -> "ChoiceT | None":
        for opt in cls:
            if opt.value == opt_user:
                return opt

        return None
