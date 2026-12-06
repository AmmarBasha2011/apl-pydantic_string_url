"""مولّد تلقائياً — مكتبة pydantic_string_url لـ APL.

مكتبة pydantic_string_url للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydantic_string_url، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDANTIC_STRING_URL_FUNCS = {
    "بيدانتيك_نص_ورل_أي_هتب_ورل": "pydantic_string_url.AnyHttpUrl",
    "بيدانتيك_نص_ورل_أي_ورل": "pydantic_string_url.AnyUrl",
    "بيدانتيك_نص_ورل_أي_ويبسوكيت_ورل": "pydantic_string_url.AnyWebsocketUrl",
    "بيدانتيك_نص_ورل_فاليدات_ورل": "pydantic_string_url.validate_url",
    "بيدانتيك_نص_ورل_فتب_ورل": "pydantic_string_url.FtpUrl",
    "بيدانتيك_نص_ورل_ملف_ورل": "pydantic_string_url.FileUrl",
    "بيدانتيك_نص_ورل_هتب_ورل": "pydantic_string_url.HttpUrl",
    "بيدانتيك_نص_ورل_ويبسوكيت_ورل": "pydantic_string_url.WebsocketUrl",
}

PYDANTIC_STRING_URL_CONSTS = {
}

IMPORT_MODULES = ['pydantic_string_url']
IMPORT_CHECK = r"(?<![\w.])(?:pydantic_string_url)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDANTIC_STRING_URL_HELP = [
    "# pydantic_string_url - مكتبة pydantic_string_url للغة APL",
]

_PYDANTIC_STRING_URL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydantic_string_url_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDANTIC_STRING_URL_CONSTS:
        return PYDANTIC_STRING_URL_CONSTS[word]
    if word in PYDANTIC_STRING_URL_FUNCS:
        return PYDANTIC_STRING_URL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDANTIC_STRING_URL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDANTIC_STRING_URL_TOKEN.sub(_pydantic_string_url_replace, text)
