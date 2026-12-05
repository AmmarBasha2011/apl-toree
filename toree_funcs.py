"""مولّد تلقائياً — مكتبة toree لـ APL.

مكتبة toree للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية toree، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOREE_FUNCS = {
    "توري_تورياب_توري_اب": "toree.toreeapp.ToreeApp",
    "توري_تورياب_توري_اب_بدء": "toree.toreeapp.ToreeApp.start",
    "توري_تورياب_توري_ينستال": "toree.toreeapp.ToreeInstall",
    "توري_تورياب_توري_ينستال_إنشاء_كيرنيل_جسون": "toree.toreeapp.ToreeInstall.create_kernel_json",
    "توري_تورياب_توري_ينستال_بارس_كوماند_سطر": "toree.toreeapp.ToreeInstall.parse_command_line",
    "توري_تورياب_توري_ينستال_بدء": "toree.toreeapp.ToreeInstall.start",
    "توري_تورياب_مين": "toree.toreeapp.main",
}

TOREE_CONSTS = {
    "توري_تورياب_SPARK_HOME": "toree.toreeapp.SPARK_HOME",
    "توري_تورياب_TOREE_OPTS": "toree.toreeapp.TOREE_OPTS",
    "توري_تورياب_TOREE_SPARK_OPTS": "toree.toreeapp.TOREE_SPARK_OPTS",
    "توري_تورياب_افتراضي_ينتيربريتير": "toree.toreeapp.DEFAULT_INTERPRETER",
    "توري_تورياب_بيثون_EXEC": "toree.toreeapp.PYTHON_EXEC",
    "توري_تورياب_بيثون_PATH": "toree.toreeapp.PYTHON_PATH",
}

IMPORT_MODULES = ['toree', 'toree.toreeapp']
IMPORT_CHECK = r"(?<![\w.])(?:toree)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOREE_HELP = [
    "# toree - مكتبة toree للغة APL",
]

_TOREE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _toree_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOREE_CONSTS:
        return TOREE_CONSTS[word]
    if word in TOREE_FUNCS:
        return TOREE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOREE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOREE_TOKEN.sub(_toree_replace, text)
