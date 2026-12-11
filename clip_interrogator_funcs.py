"""مولّد تلقائياً — مكتبة clip_interrogator لـ APL.

مكتبة clip_interrogator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية clip_interrogator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLIP_INTERROGATOR_FUNCS = {
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_إعداد": "clip_interrogator.clip_interrogator.Config",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_إعداد_ابلي_لو_فرام_ديفاولتس": "clip_interrogator.clip_interrogator.Config.apply_low_vram_defaults",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_حمّل_قائمة": "clip_interrogator.clip_interrogator.load_list",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_قائمة_كابتيون_موديلس": "clip_interrogator.clip_interrogator.list_caption_models",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_قائمة_كليب_موديلس": "clip_interrogator.clip_interrogator.list_clip_models",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_لابيل_تابل": "clip_interrogator.clip_interrogator.LabelTable",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_لابيل_تابل_رانك": "clip_interrogator.clip_interrogator.LabelTable.rank",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_ينتيروجاتور": "clip_interrogator.clip_interrogator.Interrogator",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_ينتيروجاتور_جينيرات_كابتيون": "clip_interrogator.clip_interrogator.Interrogator.generate_caption",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_ينتيروجاتور_حمّل_كابتيون_موديل": "clip_interrogator.clip_interrogator.Interrogator.load_caption_model",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_ينتيروجاتور_حمّل_كليب_موديل": "clip_interrogator.clip_interrogator.Interrogator.load_clip_model",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_ينتيروجاتور_رانك_توب": "clip_interrogator.clip_interrogator.Interrogator.rank_top",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_ينتيروجاتور_سلسلة": "clip_interrogator.clip_interrogator.Interrogator.chain",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_ينتيروجاتور_سيميلاريتي": "clip_interrogator.clip_interrogator.Interrogator.similarity",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_ينتيروجاتور_سيميلاريتيس": "clip_interrogator.clip_interrogator.Interrogator.similarities",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_ينتيروجاتور_يماج_إلى_فيتوريس": "clip_interrogator.clip_interrogator.Interrogator.image_to_features",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_ينتيروجاتور_ينتيروجات": "clip_interrogator.clip_interrogator.Interrogator.interrogate",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_ينتيروجاتور_ينتيروجات_فاست": "clip_interrogator.clip_interrogator.Interrogator.interrogate_fast",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_ينتيروجاتور_ينتيروجات_كلاسيك": "clip_interrogator.clip_interrogator.Interrogator.interrogate_classic",
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_ينتيروجاتور_ينتيروجات_نيجاتيف": "clip_interrogator.clip_interrogator.Interrogator.interrogate_negative",
}

CLIP_INTERROGATOR_CONSTS = {
    "كليب_ينتيروجاتور_كليب_ينتيروجاتور_CACHE_URL_BASE": "clip_interrogator.clip_interrogator.CACHE_URL_BASE",
}

IMPORT_MODULES = ['clip_interrogator', 'clip_interrogator.clip_interrogator']
IMPORT_CHECK = r"(?<![\w.])(?:clip_interrogator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLIP_INTERROGATOR_HELP = [
    "# clip_interrogator - مكتبة clip_interrogator للغة APL",
]

_CLIP_INTERROGATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _clip_interrogator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLIP_INTERROGATOR_CONSTS:
        return CLIP_INTERROGATOR_CONSTS[word]
    if word in CLIP_INTERROGATOR_FUNCS:
        return CLIP_INTERROGATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLIP_INTERROGATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLIP_INTERROGATOR_TOKEN.sub(_clip_interrogator_replace, text)
