from dataclasses import dataclass
from typing import Self, Type


@dataclass
class Question:
    question: str
    answers: list[str]
    correct: str

    @classmethod
    def from_dict(cls: Type["Question"], d: dict) -> "Question":
        return cls(d["question"], d["answers"], d["correct"])


@dataclass
class Ctx:
    curr_score: int = 0
    asked: int = 0

    def inc_score(self: Self) -> None:
        self.curr_score += 1

    def inc_asked(self: Self) -> None:
        self.asked += 1

    def pretty_score(self: Self) -> str:
        return f"{self.curr_score}/{self.asked}"

    def as_perc(self: Self) -> str:
        perc: float = self.curr_score / self.asked * 100
        return f"{perc:.1f}%"
