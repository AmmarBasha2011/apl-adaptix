"""مولّد تلقائياً — مكتبة adaptix لـ APL.

مكتبة adaptix للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adaptix، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADAPTIX_FUNCS = {
    "ادابتيكس_اجريجات_كانوت_بروفيد": "adaptix.AggregateCannotProvide",
    "ادابتيكس_اجريجات_كانوت_بروفيد_ديريف": "adaptix.AggregateCannotProvide.derive",
    "ادابتيكس_اجريجات_كانوت_بروفيد_ديريف_وبكاستينج": "adaptix.AggregateCannotProvide.derive_upcasting",
    "ادابتيكس_اجريجات_كانوت_بروفيد_ماك": "adaptix.AggregateCannotProvide.make",
    "ادابتيكس_بروفيدير_نوت_فاوند_خطأ": "adaptix.ProviderNotFoundError",
    "ادابتيكس_حمّل_خطأ_اتحاد_حمّل_خطأ": "adaptix.load_error.UnionLoadError",
    "ادابتيكس_حمّل_خطأ_اجريجات_حمّل_خطأ": "adaptix.load_error.AggregateLoadError",
    "ادابتيكس_حمّل_خطأ_اوت_من_مدى_حمّل_خطأ": "adaptix.load_error.OutOfRangeLoadError",
    "ادابتيكس_حمّل_خطأ_باد_فاريانت_حمّل_خطأ": "adaptix.load_error.BadVariantLoadError",
    "ادابتيكس_حمّل_خطأ_حمّل_استثناء_جمّع": "adaptix.load_error.LoadExceptionGroup",
    "ادابتيكس_حمّل_خطأ_حمّل_خطأ": "adaptix.load_error.LoadError",
    "ادابتيكس_حمّل_خطأ_دوبليكاتيد_قيم_حمّل_خطأ": "adaptix.load_error.DuplicatedValuesLoadError",
    "ادابتيكس_حمّل_خطأ_فاليداتيون_حمّل_خطأ": "adaptix.load_error.ValidationLoadError",
    "ادابتيكس_حمّل_خطأ_فورمات_ميسماتش_حمّل_خطأ": "adaptix.load_error.FormatMismatchLoadError",
    "ادابتيكس_حمّل_خطأ_قيمة_حمّل_خطأ": "adaptix.load_error.ValueLoadError",
    "ادابتيكس_حمّل_خطأ_مسج_حمّل_خطأ": "adaptix.load_error.MsgLoadError",
    "ادابتيكس_حمّل_خطأ_مولتيبل_باد_فاريانت_حمّل_خطأ": "adaptix.load_error.MultipleBadVariantLoadError",
    "ادابتيكس_حمّل_خطأ_نو_ريكويريد_عناصر_حمّل_خطأ": "adaptix.load_error.NoRequiredItemsLoadError",
    "ادابتيكس_حمّل_خطأ_نو_ريكويريد_فيلدس_حمّل_خطأ": "adaptix.load_error.NoRequiredFieldsLoadError",
    "ادابتيكس_حمّل_خطأ_نوع_حمّل_خطأ": "adaptix.load_error.TypeLoadError",
    "ادابتيكس_حمّل_خطأ_يكسترا_عناصر_حمّل_خطأ": "adaptix.load_error.ExtraItemsLoadError",
    "ادابتيكس_حمّل_خطأ_يكسترا_فيلدس_حمّل_خطأ": "adaptix.load_error.ExtraFieldsLoadError",
    "ادابتيكس_حمّل_خطأ_يكسكلوديد_نوع_حمّل_خطأ": "adaptix.load_error.ExcludedTypeLoadError",
    "ادابتيكس_كانوت_بروفيد": "adaptix.CannotProvide",
}

ADAPTIX_CONSTS = {
}

IMPORT_MODULES = ['adaptix', 'adaptix.load_error']
IMPORT_CHECK = r"(?<![\w.])(?:adaptix)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADAPTIX_HELP = [
    "# adaptix - مكتبة adaptix للغة APL",
]

_ADAPTIX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adaptix_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADAPTIX_CONSTS:
        return ADAPTIX_CONSTS[word]
    if word in ADAPTIX_FUNCS:
        return ADAPTIX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADAPTIX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADAPTIX_TOKEN.sub(_adaptix_replace, text)
