"""مولّد تلقائياً — مكتبة blend_modes لـ APL.

مكتبة blend_modes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية blend_modes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BLEND_MODES_FUNCS = {
    "بليند_موديس_بليندينج_فونكتيونس_اديتيون": "blend_modes.blending_functions.addition",
    "بليند_موديس_بليندينج_فونكتيونس_جرين_ميرج": "blend_modes.blending_functions.grain_merge",
    "بليند_موديس_بليندينج_فونكتيونس_جرين_يكستراكت": "blend_modes.blending_functions.grain_extract",
    "بليند_موديس_بليندينج_فونكتيونس_داركين_فقط": "blend_modes.blending_functions.darken_only",
    "بليند_موديس_بليندينج_فونكتيونس_دودج": "blend_modes.blending_functions.dodge",
    "بليند_موديس_بليندينج_فونكتيونس_ديفيد": "blend_modes.blending_functions.divide",
    "بليند_موديس_بليندينج_فونكتيونس_سكرين": "blend_modes.blending_functions.screen",
    "بليند_موديس_بليندينج_فونكتيونس_سوبتراكت": "blend_modes.blending_functions.subtract",
    "بليند_موديس_بليندينج_فونكتيونس_سوفت_ليغت": "blend_modes.blending_functions.soft_light",
    "بليند_موديس_بليندينج_فونكتيونس_فرق": "blend_modes.blending_functions.difference",
    "بليند_موديس_بليندينج_فونكتيونس_ليغتين_فقط": "blend_modes.blending_functions.lighten_only",
    "بليند_موديس_بليندينج_فونكتيونس_مولتيبلي": "blend_modes.blending_functions.multiply",
    "بليند_موديس_بليندينج_فونكتيونس_نورمال": "blend_modes.blending_functions.normal",
    "بليند_موديس_بليندينج_فونكتيونس_هارد_ليغت": "blend_modes.blending_functions.hard_light",
    "بليند_موديس_بليندينج_فونكتيونس_وفيرلي": "blend_modes.blending_functions.overlay",
    "بليند_موديس_نوع_تشيكس_اسيرت_وباسيتي": "blend_modes.type_checks.assert_opacity",
    "بليند_موديس_نوع_تشيكس_اسيرت_يماج_فورمات": "blend_modes.type_checks.assert_image_format",
}

BLEND_MODES_CONSTS = {
}

IMPORT_MODULES = ['blend_modes', 'blend_modes.blending_functions', 'blend_modes.type_checks']
IMPORT_CHECK = r"(?<![\w.])(?:blend_modes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BLEND_MODES_HELP = [
    "# blend_modes - مكتبة blend_modes للغة APL",
]

_BLEND_MODES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _blend_modes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BLEND_MODES_CONSTS:
        return BLEND_MODES_CONSTS[word]
    if word in BLEND_MODES_FUNCS:
        return BLEND_MODES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BLEND_MODES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BLEND_MODES_TOKEN.sub(_blend_modes_replace, text)
