from enum import Enum
from typing import Self, Type

from app.lib.ctx import Question
from app.lib.dev.error import ErrApp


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

    @classmethod
    def from_question(cls: Type["ChoiceT"], q: Question) -> "ChoiceT":
        for idx, opt in enumerate(cls):
            if q.answers[idx] == q.correct:
                return opt

        raise ErrApp("invalid choices")

    def as_idx(self: Self) -> int:
        return list(ChoiceT).index(self)
