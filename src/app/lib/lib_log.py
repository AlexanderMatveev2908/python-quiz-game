from typing import Callable, Type

from app.lib.ctx import Ctx, Question
from app.paperwork.choice_t import ChoiceT
from app.paperwork.types import T


class LibLog:

    @classmethod
    def tab(cls: Type["LibLog"]) -> None:
        print("\t")

    @classmethod
    def div(cls: Type["LibLog"], multiplier: int) -> str:
        return "=" * multiplier

    @classmethod
    def double_tab(cls: Type["LibLog"]) -> None:
        for _ in range(0, 1):
            cls.tab()

    @classmethod
    def after_tab(cls: Type["LibLog"], cb: Callable[[], T]) -> T:
        cls.tab()
        return cb()

    @classmethod
    def intro(cls: Type["LibLog"]) -> None:
        print("🕹️ Welcome to the Quiz Game CLI")
        print("You will answer 5 questions.")

    @classmethod
    def log_question(cls: Type["LibLog"], idx: int, q: Question) -> None:
        cls.double_tab()

        print(f"Question {idx + 1}: {q.question}")

        for idx, ch in enumerate(ChoiceT):
            SPACE: str = " " * 2
            asw: str = q.answers[idx]
            print(f"{SPACE} {ch.value.upper()}) {asw}")

    @classmethod
    def final_score(cls: Type["LibLog"], ctx: Ctx) -> None:
        for _ in range(0, 2):
            cls.tab()

        print(cls.div(50))
        print("Quiz Results")
        print(cls.div(50))
        print(f"Score: {ctx.pretty_score()}")
        print(f"Percentage: {ctx.as_perc()}")

        cls.double_tab()

        print("✌🏼 Thanks for playing!")
