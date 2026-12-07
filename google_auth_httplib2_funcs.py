"""مولّد تلقائياً — مكتبة google_auth_httplib2 لـ APL.

مكتبة google_auth_httplib2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية google_auth_httplib2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GOOGLE_AUTH_HTTPLIB2_FUNCS = {
    "جوجل_اوث_هتبليب_2_اوثوريزيد_هتب": "google_auth_httplib2.AuthorizedHttp",
    "جوجل_اوث_هتبليب_2_اوثوريزيد_هتب_أضف_سيرتيفيكات": "google_auth_httplib2.AuthorizedHttp.add_certificate",
    "جوجل_اوث_هتبليب_2_اوثوريزيد_هتب_أغلق": "google_auth_httplib2.AuthorizedHttp.close",
    "جوجل_اوث_هتبليب_2_اوثوريزيد_هتب_ريكويست": "google_auth_httplib2.AuthorizedHttp.request",
    "جوجل_اوث_هتبليب_2_ريكويست": "google_auth_httplib2.Request",
}

GOOGLE_AUTH_HTTPLIB2_CONSTS = {
}

IMPORT_MODULES = ['google_auth_httplib2']
IMPORT_CHECK = r"(?<![\w.])(?:google_auth_httplib2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GOOGLE_AUTH_HTTPLIB2_HELP = [
    "# google_auth_httplib2 - مكتبة google_auth_httplib2 للغة APL",
]

_GOOGLE_AUTH_HTTPLIB2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _google_auth_httplib2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GOOGLE_AUTH_HTTPLIB2_CONSTS:
        return GOOGLE_AUTH_HTTPLIB2_CONSTS[word]
    if word in GOOGLE_AUTH_HTTPLIB2_FUNCS:
        return GOOGLE_AUTH_HTTPLIB2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GOOGLE_AUTH_HTTPLIB2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GOOGLE_AUTH_HTTPLIB2_TOKEN.sub(_google_auth_httplib2_replace, text)
