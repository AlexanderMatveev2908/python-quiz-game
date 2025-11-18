from dataclasses import dataclass
from typing import Type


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
    tot_questions: int = 5
