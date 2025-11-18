from app.lib.core import Core
from app.lib.ctx import Ctx, Question
from app.lib.lib_log import LibLog
from app.paperwork.choice_t import ChoiceT


def main(ctx: Ctx = Ctx(), with_intro: bool = True) -> None:
    if with_intro:
        LibLog.intro()

    questions: list[Question] = Core.read_json()

    for idx, q in enumerate(questions):
        LibLog.log_question(idx, q)
        user_ch: ChoiceT = Core.choice_asw()

        print(user_ch)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        Core.bye()
