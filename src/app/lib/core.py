import json
from pathlib import Path
import sys
from typing import Callable, Type

from app.lib.ctx import Ctx, Question
from app.lib.dev.error import ErrApp
from app.lib.lib_log import LibLog
from app.paperwork.choice_t import ChoiceT
from app.paperwork.types import T, Nullable


class Core:
    @classmethod
    def bye(cls: Type["Core"]) -> None:
        def cb() -> None:
            print("✌🏼 bye")
            sys.exit(0)

        return LibLog.after_tab(cb)

    @classmethod
    def read_json(cls: Type["Core"]) -> list[Question]:
        cwd: Path = Path.cwd()
        json_file: Path = cwd / "src" / "app" / "assets" / "data.json"
        json_data: str = json_file.read_text()
        dicts: list[dict] = json.loads(json_data)

        instances: list[Question] = [Question.from_dict(x) for x in dicts]

        return instances

    @classmethod
    def __in_loop(cls: Type["Core"], cb: Callable[[], T], if_err: str) -> T:
        while True:
            try:
                res: T = cb()

                if res is not None:
                    return res
            except Exception as err:
                msg: str

                if isinstance(err, ErrApp):
                    msg = err.msg
                else:
                    msg = if_err

                ErrApp.err_log(msg)

    @classmethod
    def choice_asw(cls: Type["Core"]) -> ChoiceT:
        msg_err: str = "invalid input! Please enter A, B, C or D."

        def cb() -> ChoiceT:
            ch: str = input("Enter your answer (A, B, C, or D): ").strip().lower()

            as_enum: Nullable[ChoiceT] = ChoiceT.from_str(ch)

            if not as_enum:
                raise ErrApp(msg_err)

            return as_enum

        return cls.__in_loop(cb, msg_err)

    @classmethod
    def manage_answer(cls: Type["Core"], ctx: Ctx, q: Question, us_ch: ChoiceT) -> None:
        ctx.inc_asked()
        right_one: ChoiceT = ChoiceT.from_question(q)

        if us_ch == right_one:
            ctx.inc_score()
            print("🎉 Correct")
        else:
            print("❌ Incorrect")
            print(f"The correct answer is: {right_one.value.upper()}) {q.correct}")

        print(f"Current score: {ctx.pretty_score()}")
