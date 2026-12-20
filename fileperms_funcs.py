"""مولّد تلقائياً — مكتبة fileperms لـ APL.

مكتبة fileperms للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fileperms، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FILEPERMS_FUNCS = {
    "فايل_برمس_بيرميسيون": "fileperms.Permission",
    "فايل_برمس_بيرميسيونس": "fileperms.Permissions",
    "فايل_برمس_بيرميسيونس_إلى_صحيح": "fileperms.Permissions.to_int",
    "فايل_برمس_بيرميسيونس_إلى_فيليمود": "fileperms.Permissions.to_filemode",
    "فايل_برمس_بيرميسيونس_إلى_وكتال": "fileperms.Permissions.to_octal",
    "فايل_برمس_بيرميسيونس_ابلي": "fileperms.Permissions.apply",
    "فايل_برمس_بيرميسيونس_جلب": "fileperms.Permissions.get",
    "فايل_برمس_بيرميسيونس_ضبط": "fileperms.Permissions.set",
    "فايل_برمس_بيرميسيونس_فروم_صحيح": "fileperms.Permissions.from_int",
    "فايل_برمس_بيرميسيونس_فروم_فيليمود": "fileperms.Permissions.from_filemode",
    "فايل_برمس_بيرميسيونس_فروم_مسار": "fileperms.Permissions.from_path",
    "فايل_برمس_بيرميسيونس_فروم_وكتال": "fileperms.Permissions.from_octal",
    "فايل_برمس_فروم_صحيح": "fileperms.from_int",
    "فايل_برمس_فروم_فيليمود": "fileperms.from_filemode",
    "فايل_برمس_فروم_مسار": "fileperms.from_path",
    "فايل_برمس_فروم_وكتال": "fileperms.from_octal",
}

FILEPERMS_CONSTS = {
}

IMPORT_MODULES = ['fileperms']
IMPORT_CHECK = r"(?<![\w.])(?:fileperms)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FILEPERMS_HELP = [
    "# fileperms - مكتبة fileperms للغة APL",
]

_FILEPERMS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fileperms_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FILEPERMS_CONSTS:
        return FILEPERMS_CONSTS[word]
    if word in FILEPERMS_FUNCS:
        return FILEPERMS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FILEPERMS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FILEPERMS_TOKEN.sub(_fileperms_replace, text)
