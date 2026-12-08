"""مولّد تلقائياً — مكتبة xdatool لـ APL.

مكتبة xdatool للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xdatool، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XDATOOL_FUNCS = {
    "كسداتول_بيانات_تول": "xdatool.dataTool",
    "كسداتول_بيانات_تول_اقرأ_بيانات": "xdatool.dataTool.read_data",
    "كسداتول_بيانات_تول_ديل": "xdatool.dataTool.dell",
    "كسداتول_بيانات_تول_كونيت": "xdatool.dataTool.connet",
    "كسداتول_بيانات_تول_يميل_سيند": "xdatool.dataTool.email_send",
    "كسداتول_ديف": "xdatool.dev",
    "كسداتول_ديف_أساس": "xdatool.dev.base",
    "كسداتول_ديف_أضف_كوميت": "xdatool.dev.add_commit",
    "كسداتول_ديف_سيسيون": "xdatool.dev.session",
    "كسداتول_ديف_ميتاداتا": "xdatool.dev.metadata",
    "كسداتول_ديف_نص": "xdatool.dev.String",
    "كسداتول_ديف_ينتيجير": "xdatool.dev.Integer",
    "كسداتول_ديف_ينجين": "xdatool.dev.engine",
    "كسداتول_كلي_مين": "xdatool.cli.main",
}

XDATOOL_CONSTS = {
}

IMPORT_MODULES = ['xdatool', 'xdatool.cli']
IMPORT_CHECK = r"(?<![\w.])(?:xdatool)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XDATOOL_HELP = [
    "# xdatool - مكتبة xdatool للغة APL",
]

_XDATOOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xdatool_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XDATOOL_CONSTS:
        return XDATOOL_CONSTS[word]
    if word in XDATOOL_FUNCS:
        return XDATOOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XDATOOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XDATOOL_TOKEN.sub(_xdatool_replace, text)
