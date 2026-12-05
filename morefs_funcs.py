"""مولّد تلقائياً — مكتبة morefs لـ APL.

مكتبة morefs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية morefs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOREFS_FUNCS = {
    "موريفس_اسين_لوكال_اسينك_لوكال_ملف_سيستيم": "morefs.asyn_local.AsyncLocalFileSystem",
    "موريفس_اسين_لوكال_اسينك_لوكال_ملف_سيستيم_افتح_اسينك": "morefs.asyn_local.AsyncLocalFileSystem.open_async",
    "موريفس_اسين_لوكال_اسينك_لوكال_ملف_سيستيم_سيجن": "morefs.asyn_local.AsyncLocalFileSystem.sign",
    "موريفس_اسين_لوكال_وراب": "morefs.asyn_local.wrap",
    "موريفس_قاموس_ستور": "morefs.dict.Store",
    "موريفس_قاموس_ستور_احذف": "morefs.dict.Store.delete",
    "موريفس_قاموس_ستور_جديد_تشيلد": "morefs.dict.Store.new_child",
    "موريفس_قاموس_ستور_جلب": "morefs.dict.Store.get",
    "موريفس_قاموس_ستور_ضبط": "morefs.dict.Store.set",
    "موريفس_قاموس_قاموس_FS": "morefs.dict.DictFS",
    "موريفس_قاموس_قاموس_FS_اربط_باثس": "morefs.dict.DictFS.join_paths",
    "موريفس_قاموس_قاموس_FS_بيب_ملف": "morefs.dict.DictFS.pipe_file",
    "موريفس_قاموس_قاموس_FS_رم": "morefs.dict.DictFS.rm",
    "موريفس_قاموس_قاموس_FS_رمدير": "morefs.dict.DictFS.rmdir",
    "موريفس_قاموس_قاموس_FS_كب_ملف": "morefs.dict.DictFS.cp_file",
    "موريفس_قاموس_قاموس_FS_كريتيد": "morefs.dict.DictFS.created",
    "موريفس_قاموس_قاموس_FS_لس": "morefs.dict.DictFS.ls",
    "موريفس_قاموس_قاموس_FS_ماكيديرس": "morefs.dict.DictFS.makedirs",
    "موريفس_قاموس_قاموس_FS_مسار_أجزاء": "morefs.dict.DictFS.path_parts",
    "موريفس_قاموس_قاموس_FS_معلومات": "morefs.dict.DictFS.info",
    "موريفس_قاموس_قاموس_FS_مكدير": "morefs.dict.DictFS.mkdir",
    "موريفس_قاموس_قاموس_ملف": "morefs.dict.DictFile",
    "موريفس_قاموس_قاموس_ملف_إلى_جسون": "morefs.dict.DictFile.to_json",
    "موريفس_قاموس_قاموس_ملف_كوميت": "morefs.dict.DictFile.commit",
    "موريفس_قاموس_وسيرور": "morefs.dict.oserror",
    "موريفس_ميموري_ميم_FS": "morefs.memory.MemFS",
    "موريفس_ميموري_ميم_FS_رم": "morefs.memory.MemFS.rm",
    "موريفس_ميموري_ميم_FS_كب_ملف": "morefs.memory.MemFS.cp_file",
    "موريفس_ميموري_ميم_FS_كريتيد": "morefs.memory.MemFS.created",
    "موريفس_ميموري_ميم_FS_لس": "morefs.memory.MemFS.ls",
    "موريفس_ميموري_ميم_FS_معلومات": "morefs.memory.MemFS.info",
    "موريفس_وفيرلي_وفيرلي_ملف_سيستيم": "morefs.overlay.OverlayFileSystem",
    "موريفس_وفيرلي_وفيرلي_ملف_سيستيم_رمدير": "morefs.overlay.OverlayFileSystem.rmdir",
    "موريفس_وفيرلي_وفيرلي_ملف_سيستيم_سيجن": "morefs.overlay.OverlayFileSystem.sign",
    "موريفس_وفيرلي_وفيرلي_ملف_سيستيم_كب_ملف": "morefs.overlay.OverlayFileSystem.cp_file",
    "موريفس_وفيرلي_وفيرلي_ملف_سيستيم_كريتيد": "morefs.overlay.OverlayFileSystem.created",
    "موريفس_وفيرلي_وفيرلي_ملف_سيستيم_لس": "morefs.overlay.OverlayFileSystem.ls",
    "موريفس_وفيرلي_وفيرلي_ملف_سيستيم_ماكيديرس": "morefs.overlay.OverlayFileSystem.makedirs",
    "موريفس_وفيرلي_وفيرلي_ملف_سيستيم_معلومات": "morefs.overlay.OverlayFileSystem.info",
    "موريفس_وفيرلي_وفيرلي_ملف_سيستيم_مكدير": "morefs.overlay.OverlayFileSystem.mkdir",
    "موريفس_وفيرلي_وفيرلي_ملف_سيستيم_موديفيد": "morefs.overlay.OverlayFileSystem.modified",
}

MOREFS_CONSTS = {
}

IMPORT_MODULES = ['morefs', 'morefs.asyn_local', 'morefs.dict', 'morefs.memory', 'morefs.overlay']
IMPORT_CHECK = r"(?<![\w.])(?:morefs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOREFS_HELP = [
    "# morefs - مكتبة morefs للغة APL",
]

_MOREFS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _morefs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOREFS_CONSTS:
        return MOREFS_CONSTS[word]
    if word in MOREFS_FUNCS:
        return MOREFS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOREFS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOREFS_TOKEN.sub(_morefs_replace, text)
