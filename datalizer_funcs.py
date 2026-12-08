"""مولّد تلقائياً — مكتبة datalizer لـ APL.

مكتبة datalizer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datalizer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATALIZER_FUNCS = {
    "داتاليزير_بريبروسيسور_بريبروسيس_بيانات": "datalizer.preprocessor.preprocess_data",
    "داتاليزير_بريبروسيسور_ريكوميند_ابروتش": "datalizer.preprocessor.recommend_approach",
    "داتاليزير_كلينير_تشيك_فور_يسويس": "datalizer.cleaner.check_for_issues",
    "داتاليزير_كلينير_كلين_باسيك": "datalizer.cleaner.clean_basic",
    "داتاليزير_لودير_حمّل_بيانات": "datalizer.loader.load_data",
    "داتاليزير_وتيلس_ريكويريس_نوميريك_بيانات": "datalizer.utils.requires_numeric_data",
}

DATALIZER_CONSTS = {
}

IMPORT_MODULES = ['datalizer', 'datalizer.cleaner', 'datalizer.loader', 'datalizer.preprocessor', 'datalizer.utils']
IMPORT_CHECK = r"(?<![\w.])(?:datalizer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATALIZER_HELP = [
    "# datalizer - مكتبة datalizer للغة APL",
]

_DATALIZER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datalizer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATALIZER_CONSTS:
        return DATALIZER_CONSTS[word]
    if word in DATALIZER_FUNCS:
        return DATALIZER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATALIZER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATALIZER_TOKEN.sub(_datalizer_replace, text)
