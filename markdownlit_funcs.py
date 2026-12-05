"""مولّد تلقائياً — مكتبة markdownlit لـ APL.

مكتبة markdownlit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية markdownlit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MARKDOWNLIT_FUNCS = {
    "ماركدونليت_كس": "markdownlit.css",
    "ماركدونليت_ماركدون_ليت_يكستينسيون": "markdownlit.MarkdownLitExtension",
    "ماركدونليت_ماركدون_ليت_يكستينسيون_مدّد_ماركدون": "markdownlit.MarkdownLitExtension.extendMarkdown",
    "ماركدونليت_مد": "markdownlit.md",
    "ماركدونليت_مدليت": "markdownlit.mdlit",
}

MARKDOWNLIT_CONSTS = {
    "ماركدونليت_ARROW_RE": "markdownlit.ARROW_RE",
    "ماركدونليت_AT_SIGN_RE": "markdownlit.AT_SIGN_RE",
    "ماركدونليت_COLOR_RE": "markdownlit.COLOR_RE",
    "ماركدونليت_STYLE_HTML": "markdownlit.STYLE_HTML",
    "ماركدونليت_داوبل_DASH_RE": "markdownlit.DOUBLE_DASH_RE",
}

IMPORT_MODULES = ['markdownlit']
IMPORT_CHECK = r"(?<![\w.])(?:markdownlit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MARKDOWNLIT_HELP = [
    "# markdownlit - مكتبة markdownlit للغة APL",
]

_MARKDOWNLIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _markdownlit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MARKDOWNLIT_CONSTS:
        return MARKDOWNLIT_CONSTS[word]
    if word in MARKDOWNLIT_FUNCS:
        return MARKDOWNLIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MARKDOWNLIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MARKDOWNLIT_TOKEN.sub(_markdownlit_replace, text)
