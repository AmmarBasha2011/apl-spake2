"""مولّد تلقائياً — مكتبة spake2 لـ APL.

مكتبة spake2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spake2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPAKE2_FUNCS = {
    "سباك_2_جراوبس_باسورد_إلى_سكالار": "spake2.groups.password_to_scalar",
    "سباك_2_جراوبس_يكسباند_اربيتراري_يليمينت_سيد": "spake2.groups.expand_arbitrary_element_seed",
    "سباك_2_جراوبس_يكسباند_باسورد": "spake2.groups.expand_password",
    "سباك_2_جراوبس_ينتيجير_جمّع": "spake2.groups.IntegerGroup",
    "سباك_2_جراوبس_ينتيجير_جمّع_اربيتراري_يليمينت": "spake2.groups.IntegerGroup.arbitrary_element",
    "سباك_2_جراوبس_ينتيجير_جمّع_باسورد_إلى_سكالار": "spake2.groups.IntegerGroup.password_to_scalar",
    "سباك_2_جراوبس_ينتيجير_جمّع_بايتات_إلى_سكالار": "spake2.groups.IntegerGroup.bytes_to_scalar",
    "سباك_2_جراوبس_ينتيجير_جمّع_بايتات_إلى_يليمينت": "spake2.groups.IntegerGroup.bytes_to_element",
    "سباك_2_جراوبس_ينتيجير_جمّع_سكالار_إلى_بايتات": "spake2.groups.IntegerGroup.scalar_to_bytes",
    "سباك_2_جراوبس_ينتيجير_جمّع_عشوائي_سكالار": "spake2.groups.IntegerGroup.random_scalar",
    "سباك_2_جراوبس_ينتيجير_جمّع_وردير": "spake2.groups.IntegerGroup.order",
    "سباك_2_سباك_2_SPAKE_خطأ": "spake2.spake2.SPAKEError",
    "سباك_2_سباك_2_ريفليكتيون_ثوارتيد": "spake2.spake2.ReflectionThwarted",
    "سباك_2_سباك_2_سباكي2_A": "spake2.spake2.SPAKE2_A",
    "سباك_2_سباك_2_سباكي2_A_X_مسج": "spake2.spake2.SPAKE2_A.X_msg",
    "سباك_2_سباك_2_سباكي2_A_Y_مسج": "spake2.spake2.SPAKE2_A.Y_msg",
    "سباك_2_سباك_2_سباكي2_A_مي_بليندينج": "spake2.spake2.SPAKE2_A.my_blinding",
    "سباك_2_سباك_2_سباكي2_A_مي_ونبليندينج": "spake2.spake2.SPAKE2_A.my_unblinding",
    "سباك_2_سباك_2_سباكي2_B": "spake2.spake2.SPAKE2_B",
    "سباك_2_سباك_2_سباكي2_B_X_مسج": "spake2.spake2.SPAKE2_B.X_msg",
    "سباك_2_سباك_2_سباكي2_B_Y_مسج": "spake2.spake2.SPAKE2_B.Y_msg",
    "سباك_2_سباك_2_سباكي2_B_مي_بليندينج": "spake2.spake2.SPAKE2_B.my_blinding",
    "سباك_2_سباك_2_سباكي2_B_مي_ونبليندينج": "spake2.spake2.SPAKE2_B.my_unblinding",
    "سباك_2_سباك_2_سباكي2_متماثل": "spake2.spake2.SPAKE2_Symmetric",
    "سباك_2_سباك_2_سباكي2_متماثل_مي_بليندينج": "spake2.spake2.SPAKE2_Symmetric.my_blinding",
    "سباك_2_سباك_2_سباكي2_متماثل_مي_ونبليندينج": "spake2.spake2.SPAKE2_Symmetric.my_unblinding",
    "سباك_2_سباك_2_سباكي2_متماثل_هاش_بارامس": "spake2.spake2.SPAKE2_Symmetric.hash_params",
    "سباك_2_سباك_2_سيرياليزيد_تو_يرلي": "spake2.spake2.SerializedTooEarly",
    "سباك_2_سباك_2_فقط_استدعاء_بدء_ونك": "spake2.spake2.OnlyCallStartOnce",
    "سباك_2_سباك_2_فقط_استدعاء_فينيش_ونك": "spake2.spake2.OnlyCallFinishOnce",
    "سباك_2_سباك_2_فيناليز_سباكي2": "spake2.spake2.finalize_SPAKE2",
    "سباك_2_سباك_2_فيناليز_سباكي2_متماثل": "spake2.spake2.finalize_SPAKE2_symmetric",
    "سباك_2_سباك_2_ورونج_جمّع_خطأ": "spake2.spake2.WrongGroupError",
    "سباك_2_سباك_2_ورونج_سيد_سيرياليزيد": "spake2.spake2.WrongSideSerialized",
    "سباك_2_سباك_2_وف_سيديس": "spake2.spake2.OffSides",
    "سباك_2_وتيل_بايتات_إلى_رقم": "spake2.util.bytes_to_number",
    "سباك_2_وتيل_جينيرات_ماسك": "spake2.util.generate_mask",
    "سباك_2_وتيل_حجم_بايتات": "spake2.util.size_bytes",
    "سباك_2_وتيل_حجم_بيتس": "spake2.util.size_bits",
    "سباك_2_وتيل_رقم_إلى_بايتات": "spake2.util.number_to_bytes",
    "سباك_2_وتيل_عشوائي_قائمة_من_ينتس": "spake2.util.random_list_of_ints",
    "سباك_2_وتيل_قائمة_من_ينتس_إلى_رقم": "spake2.util.list_of_ints_to_number",
    "سباك_2_وتيل_ماسك_قائمة_من_ينتس": "spake2.util.mask_list_of_ints",
    "سباك_2_وتيل_ونبياسيد_راندرانج": "spake2.util.unbiased_randrange",
    "سباك_2_يد_25519_باسيك_أضف_يليمينتس": "spake2.ed25519_basic.add_elements",
    "سباك_2_يد_25519_باسيك_اربيتراري_يليمينت": "spake2.ed25519_basic.arbitrary_element",
    "سباك_2_يد_25519_باسيك_بايتات_إلى_سكالار": "spake2.ed25519_basic.bytes_to_scalar",
    "سباك_2_يد_25519_باسيك_بايتات_إلى_كلامبيد_سكالار": "spake2.ed25519_basic.bytes_to_clamped_scalar",
    "سباك_2_يد_25519_باسيك_بايتات_إلى_ونكنون_جمّع_يليمينت": "spake2.ed25519_basic.bytes_to_unknown_group_element",
    "سباك_2_يد_25519_باسيك_بايتات_إلى_يليمينت": "spake2.ed25519_basic.bytes_to_element",
    "سباك_2_يد_25519_باسيك_داوبل_يليمينت": "spake2.ed25519_basic.double_element",
    "سباك_2_يد_25519_باسيك_ديكوديبوينت": "spake2.ed25519_basic.decodepoint",
    "سباك_2_يد_25519_باسيك_سكالار_إلى_بايتات": "spake2.ed25519_basic.scalar_to_bytes",
    "سباك_2_يد_25519_باسيك_سكالارمولت_يليمينت": "spake2.ed25519_basic.scalarmult_element",
    "سباك_2_يد_25519_باسيك_سكالارمولت_يليمينت_ساف_سلو": "spake2.ed25519_basic.scalarmult_element_safe_slow",
    "سباك_2_يد_25519_باسيك_عشوائي_سكالار": "spake2.ed25519_basic.random_scalar",
    "سباك_2_يد_25519_باسيك_كسريكوفير": "spake2.ed25519_basic.xrecover",
    "سباك_2_يد_25519_باسيك_كسفورم_افين_إلى_يكستينديد": "spake2.ed25519_basic.xform_affine_to_extended",
    "سباك_2_يد_25519_باسيك_كسفورم_يكستينديد_إلى_افين": "spake2.ed25519_basic.xform_extended_to_affine",
    "سباك_2_يد_25519_باسيك_نوت_عند_كورف": "spake2.ed25519_basic.NotOnCurve",
    "سباك_2_يد_25519_باسيك_هل_يكستينديد_زيرو": "spake2.ed25519_basic.is_extended_zero",
    "سباك_2_يد_25519_باسيك_يسونكورف": "spake2.ed25519_basic.isoncurve",
    "سباك_2_يد_25519_باسيك_يليمينت": "spake2.ed25519_basic.Element",
    "سباك_2_يد_25519_باسيك_يليمينت_أضف": "spake2.ed25519_basic.Element.add",
    "سباك_2_يد_25519_باسيك_يليمينت_سكالارمولت": "spake2.ed25519_basic.Element.scalarmult",
    "سباك_2_يد_25519_باسيك_يليمينت_سوبتراكت": "spake2.ed25519_basic.Element.subtract",
    "سباك_2_يد_25519_باسيك_يليمينت_من_ونكنون_جمّع": "spake2.ed25519_basic.ElementOfUnknownGroup",
    "سباك_2_يد_25519_باسيك_يليمينت_من_ونكنون_جمّع_أضف": "spake2.ed25519_basic.ElementOfUnknownGroup.add",
    "سباك_2_يد_25519_باسيك_يليمينت_من_ونكنون_جمّع_إلى_بايتات": "spake2.ed25519_basic.ElementOfUnknownGroup.to_bytes",
    "سباك_2_يد_25519_باسيك_يليمينت_من_ونكنون_جمّع_سكالارمولت": "spake2.ed25519_basic.ElementOfUnknownGroup.scalarmult",
    "سباك_2_يد_25519_باسيك_يليمينت_نيجات": "spake2.ed25519_basic.Element.negate",
    "سباك_2_يد_25519_باسيك_ينف": "spake2.ed25519_basic.inv",
    "سباك_2_يد_25519_باسيك_ينكوديبوينت": "spake2.ed25519_basic.encodepoint",
}

SPAKE2_CONSTS = {
    "سباك_2_يد_25519_باسيك_I": "spake2.ed25519_basic.I",
    "سباك_2_يد_25519_باسيك_L": "spake2.ed25519_basic.L",
    "سباك_2_يد_25519_باسيك_Q": "spake2.ed25519_basic.Q",
}

IMPORT_MODULES = ['spake2', 'spake2.ed25519_basic', 'spake2.groups', 'spake2.spake2', 'spake2.util']
IMPORT_CHECK = r"(?<![\w.])(?:spake2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPAKE2_HELP = [
    "# spake2 - مكتبة spake2 للغة APL",
]

_SPAKE2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spake2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPAKE2_CONSTS:
        return SPAKE2_CONSTS[word]
    if word in SPAKE2_FUNCS:
        return SPAKE2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPAKE2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPAKE2_TOKEN.sub(_spake2_replace, text)
