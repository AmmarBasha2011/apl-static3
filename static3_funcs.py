"""مولّد تلقائياً — مكتبة static3 لـ APL.

مكتبة static للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية static، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STATIC3_FUNCS = {
    "ستاتيك_أساس_ماجيك": "static.BaseMagic",
    "ستاتيك_أساس_ماجيك_بودي": "static.BaseMagic.body",
    "ستاتيك_أساس_ماجيك_جديد_مسار": "static.BaseMagic.new_path",
    "ستاتيك_أساس_ماجيك_كونديتيونس": "static.BaseMagic.conditions",
    "ستاتيك_أساس_ماجيك_مطابقات": "static.BaseMagic.matches",
    "ستاتيك_أساس_ماجيك_ملف_ليك": "static.BaseMagic.file_like",
    "ستاتيك_أساس_ماجيك_ولد_مسار": "static.BaseMagic.old_path",
    "ستاتيك_أساس_ماجيك_يكسيستس": "static.BaseMagic.exists",
    "ستاتيك_تكرار_اند_أغلق": "static.iter_and_close",
    "ستاتيك_تيست": "static.test",
    "ستاتيك_جينشي_ماجيك": "static.GenshiMagic",
    "ستاتيك_جينشي_ماجيك_بودي": "static.GenshiMagic.body",
    "ستاتيك_ستاتوس_اب": "static.StatusApp",
    "ستاتيك_شوك": "static.Shock",
    "ستاتيك_كلينج": "static.Cling",
    "ستاتيك_كلينج_وراب": "static.cling_wrap",
    "ستاتيك_كوماند": "static.command",
    "ستاتيك_كيد_ماجيك": "static.KidMagic",
    "ستاتيك_كيد_ماجيك_بودي": "static.KidMagic.body",
    "ستاتيك_ماجيك_خطأ": "static.MagicError",
    "ستاتيك_نص_ماجيك": "static.StringMagic",
    "ستاتيك_نص_ماجيك_بودي": "static.StringMagic.body",
    "ستاتيك_و": "static.u",
}

STATIC3_CONSTS = {
}

IMPORT_MODULES = ['static']
IMPORT_CHECK = r"(?<![\w.])(?:static)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STATIC3_HELP = [
    "# static3 - مكتبة static للغة APL",
]

_STATIC3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _static3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STATIC3_CONSTS:
        return STATIC3_CONSTS[word]
    if word in STATIC3_FUNCS:
        return STATIC3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STATIC3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STATIC3_TOKEN.sub(_static3_replace, text)
