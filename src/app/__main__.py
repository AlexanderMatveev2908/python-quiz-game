from app.lib.core import Core
from app.lib.ctx import Ctx, Question
from app.lib.lib_log import LibLog
from app.paperwork.choice_t import ChoiceT

# ? suggested terminal font to see fancy emoji => FiraCode Nerd Font


def main(ctx: Ctx = Ctx(), with_intro: bool = True) -> None:
    if with_intro:
        LibLog.intro()

    questions: list[Question] = Core.read_json()

    for idx, q in enumerate(questions):
        LibLog.log_question(idx, q)
        user_ch: ChoiceT = Core.choice_asw()

        Core.manage_answer(ctx, q, user_ch)

    LibLog.final_score(ctx)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        Core.bye()
