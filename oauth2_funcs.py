"""مولّد تلقائياً — مكتبة oauth2 لـ APL.

مكتبة oauth2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oauth2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OAUTH2_FUNCS = {
    "وث_2_إلى_وتف_8": "oauth2.to_utf8",
    "وث_2_إلى_وتف_8_وبتيونال_مكرر": "oauth2.to_utf8_optional_iterator",
    "وث_2_إلى_وتف_8_يف_نص": "oauth2.to_utf8_if_string",
    "وث_2_إلى_ونيكود": "oauth2.to_unicode",
    "وث_2_إلى_ونيكود_وبتيونال_مكرر": "oauth2.to_unicode_optional_iterator",
    "وث_2_إلى_ونيكود_يف_نص": "oauth2.to_unicode_if_string",
    "وث_2_بويلد_اوثينتيكات_هيدير": "oauth2.build_authenticate_header",
    "وث_2_بويلد_كسوث_نص": "oauth2.build_xoauth_string",
    "وث_2_توكين": "oauth2.Token",
    "وث_2_توكين_إلى_نص": "oauth2.Token.to_string",
    "وث_2_توكين_جلب_رد_نداء_ورل": "oauth2.Token.get_callback_url",
    "وث_2_توكين_ضبط_رد_نداء": "oauth2.Token.set_callback",
    "وث_2_توكين_ضبط_فيريفير": "oauth2.Token.set_verifier",
    "وث_2_توكين_فروم_نص": "oauth2.Token.from_string",
    "وث_2_جينيرات_تيميستامب": "oauth2.generate_timestamp",
    "وث_2_جينيرات_فيريفير": "oauth2.generate_verifier",
    "وث_2_جينيرات_نونك": "oauth2.generate_nonce",
    "وث_2_خطأ": "oauth2.Error",
    "وث_2_ريكويست": "oauth2.Request",
    "وث_2_ريكويست_إلى_بوستداتا": "oauth2.Request.to_postdata",
    "وث_2_ريكويست_إلى_هيدير": "oauth2.Request.to_header",
    "وث_2_ريكويست_إلى_ورل": "oauth2.Request.to_url",
    "وث_2_ريكويست_جلب_باراميتير": "oauth2.Request.get_parameter",
    "وث_2_ريكويست_جلب_نورماليزيد_باراميتيرس": "oauth2.Request.get_normalized_parameters",
    "وث_2_ريكويست_جلب_نونوث_باراميتيرس": "oauth2.Request.get_nonoauth_parameters",
    "وث_2_ريكويست_سيجن_ريكويست": "oauth2.Request.sign_request",
    "وث_2_ريكويست_فروم_توكين_اند_رد_نداء": "oauth2.Request.from_token_and_callback",
    "وث_2_ريكويست_فروم_ريكويست": "oauth2.Request.from_request",
    "وث_2_ريكويست_فروم_كونسومير_اند_توكين": "oauth2.Request.from_consumer_and_token",
    "وث_2_ريكويست_ماك_تيميستامب": "oauth2.Request.make_timestamp",
    "وث_2_ريكويست_ماك_نونك": "oauth2.Request.make_nonce",
    "وث_2_سيتير": "oauth2.setter",
    "وث_2_سيجناتور_ميثود": "oauth2.SignatureMethod",
    "وث_2_سيجناتور_ميثود_HMAC_SHA1": "oauth2.SignatureMethod_HMAC_SHA1",
    "وث_2_سيجناتور_ميثود_HMAC_SHA1_سيجن": "oauth2.SignatureMethod_HMAC_SHA1.sign",
    "وث_2_سيجناتور_ميثود_HMAC_SHA1_سيجنينج_أساس": "oauth2.SignatureMethod_HMAC_SHA1.signing_base",
    "وث_2_سيجناتور_ميثود_بلينتيكست": "oauth2.SignatureMethod_PLAINTEXT",
    "وث_2_سيجناتور_ميثود_بلينتيكست_سيجن": "oauth2.SignatureMethod_PLAINTEXT.sign",
    "وث_2_سيجناتور_ميثود_بلينتيكست_سيجنينج_أساس": "oauth2.SignatureMethod_PLAINTEXT.signing_base",
    "وث_2_سيجناتور_ميثود_تشيك": "oauth2.SignatureMethod.check",
    "وث_2_سيجناتور_ميثود_سيجن": "oauth2.SignatureMethod.sign",
    "وث_2_سيجناتور_ميثود_سيجنينج_أساس": "oauth2.SignatureMethod.signing_base",
    "وث_2_سيرفير": "oauth2.Server",
    "وث_2_سيرفير_أضف_سيجناتور_ميثود": "oauth2.Server.add_signature_method",
    "وث_2_سيرفير_بويلد_اوثينتيكات_هيدير": "oauth2.Server.build_authenticate_header",
    "وث_2_سيرفير_فيريفي_ريكويست": "oauth2.Server.verify_request",
    "وث_2_كلينت": "oauth2.Client",
    "وث_2_كلينت_ريكويست": "oauth2.Client.request",
    "وث_2_كلينت_ضبط_سيجناتور_ميثود": "oauth2.Client.set_signature_method",
    "وث_2_كلينتس_سمتب_SMTP": "oauth2.clients.smtp.SMTP",
    "وث_2_كلينتس_سمتب_SMTP_اوثينتيكات": "oauth2.clients.smtp.SMTP.authenticate",
    "وث_2_كلينتس_يماب_IMAP4_SSL": "oauth2.clients.imap.IMAP4_SSL",
    "وث_2_كلينتس_يماب_IMAP4_SSL_اوثينتيكات": "oauth2.clients.imap.IMAP4_SSL.authenticate",
    "وث_2_كونسومير": "oauth2.Consumer",
    "وث_2_ميسينج_سيجناتور": "oauth2.MissingSignature",
    "وث_2_يسكاب": "oauth2.escape",
}

OAUTH2_CONSTS = {
    "وث_2_HTTP_ميثود": "oauth2.HTTP_METHOD",
    "وث_2_OAUTH_فيرسيون": "oauth2.OAUTH_VERSION",
    "وث_2_PY3": "oauth2.PY3",
    "وث_2_سيجناتور_ميثود_2": "oauth2.SIGNATURE_METHOD",
}

IMPORT_MODULES = ['oauth2', 'oauth2.clients.imap', 'oauth2.clients.smtp']
IMPORT_CHECK = r"(?<![\w.])(?:oauth2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OAUTH2_HELP = [
    "# oauth2 - مكتبة oauth2 للغة APL",
]

_OAUTH2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oauth2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OAUTH2_CONSTS:
        return OAUTH2_CONSTS[word]
    if word in OAUTH2_FUNCS:
        return OAUTH2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OAUTH2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OAUTH2_TOKEN.sub(_oauth2_replace, text)
