# مكتبة oauth2 للغة APL

مكتبة oauth2 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oauth2`.

## التثبيت

```
عمار مكتبة تحميل oauth2
```

أو من داخل مشروعك:

```apl
استورد oauth2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `oauth2`، فلازم تكون متسطبة:

```
pip install oauth2
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 56، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وث_2_إلى_وتف_8` | `oauth2.to_utf8` | دالة |
| `وث_2_إلى_وتف_8_وبتيونال_مكرر` | `oauth2.to_utf8_optional_iterator` | دالة |
| `وث_2_إلى_وتف_8_يف_نص` | `oauth2.to_utf8_if_string` | دالة |
| `وث_2_إلى_ونيكود` | `oauth2.to_unicode` | دالة |
| `وث_2_إلى_ونيكود_وبتيونال_مكرر` | `oauth2.to_unicode_optional_iterator` | دالة |
| `وث_2_إلى_ونيكود_يف_نص` | `oauth2.to_unicode_if_string` | دالة |
| `وث_2_بويلد_اوثينتيكات_هيدير` | `oauth2.build_authenticate_header` | دالة |
| `وث_2_بويلد_كسوث_نص` | `oauth2.build_xoauth_string` | دالة |
| `وث_2_توكين` | `oauth2.Token` | دالة |
| `وث_2_توكين_إلى_نص` | `oauth2.Token.to_string` | دالة |
| `وث_2_توكين_جلب_رد_نداء_ورل` | `oauth2.Token.get_callback_url` | دالة |
| `وث_2_توكين_ضبط_رد_نداء` | `oauth2.Token.set_callback` | دالة |
| `وث_2_توكين_ضبط_فيريفير` | `oauth2.Token.set_verifier` | دالة |
| `وث_2_توكين_فروم_نص` | `oauth2.Token.from_string` | دالة |
| `وث_2_جينيرات_تيميستامب` | `oauth2.generate_timestamp` | دالة |
| `وث_2_جينيرات_فيريفير` | `oauth2.generate_verifier` | دالة |
| `وث_2_جينيرات_نونك` | `oauth2.generate_nonce` | دالة |
| `وث_2_خطأ` | `oauth2.Error` | دالة |
| `وث_2_ريكويست` | `oauth2.Request` | دالة |
| `وث_2_ريكويست_إلى_بوستداتا` | `oauth2.Request.to_postdata` | دالة |
| `وث_2_ريكويست_إلى_هيدير` | `oauth2.Request.to_header` | دالة |
| `وث_2_ريكويست_إلى_ورل` | `oauth2.Request.to_url` | دالة |
| `وث_2_ريكويست_جلب_باراميتير` | `oauth2.Request.get_parameter` | دالة |
| `وث_2_ريكويست_جلب_نورماليزيد_باراميتيرس` | `oauth2.Request.get_normalized_parameters` | دالة |
| `وث_2_ريكويست_جلب_نونوث_باراميتيرس` | `oauth2.Request.get_nonoauth_parameters` | دالة |
| `وث_2_ريكويست_سيجن_ريكويست` | `oauth2.Request.sign_request` | دالة |
| `وث_2_ريكويست_فروم_توكين_اند_رد_نداء` | `oauth2.Request.from_token_and_callback` | دالة |
| `وث_2_ريكويست_فروم_ريكويست` | `oauth2.Request.from_request` | دالة |
| `وث_2_ريكويست_فروم_كونسومير_اند_توكين` | `oauth2.Request.from_consumer_and_token` | دالة |
| `وث_2_ريكويست_ماك_تيميستامب` | `oauth2.Request.make_timestamp` | دالة |
| `وث_2_ريكويست_ماك_نونك` | `oauth2.Request.make_nonce` | دالة |
| `وث_2_سيتير` | `oauth2.setter` | دالة |
| `وث_2_سيجناتور_ميثود` | `oauth2.SignatureMethod` | دالة |
| `وث_2_سيجناتور_ميثود_HMAC_SHA1` | `oauth2.SignatureMethod_HMAC_SHA1` | دالة |
| `وث_2_سيجناتور_ميثود_HMAC_SHA1_سيجن` | `oauth2.SignatureMethod_HMAC_SHA1.sign` | دالة |
| `وث_2_سيجناتور_ميثود_HMAC_SHA1_سيجنينج_أساس` | `oauth2.SignatureMethod_HMAC_SHA1.signing_base` | دالة |
| `وث_2_سيجناتور_ميثود_بلينتيكست` | `oauth2.SignatureMethod_PLAINTEXT` | دالة |
| `وث_2_سيجناتور_ميثود_بلينتيكست_سيجن` | `oauth2.SignatureMethod_PLAINTEXT.sign` | دالة |
| `وث_2_سيجناتور_ميثود_بلينتيكست_سيجنينج_أساس` | `oauth2.SignatureMethod_PLAINTEXT.signing_base` | دالة |
| `وث_2_سيجناتور_ميثود_تشيك` | `oauth2.SignatureMethod.check` | دالة |
| `وث_2_سيجناتور_ميثود_سيجن` | `oauth2.SignatureMethod.sign` | دالة |
| `وث_2_سيجناتور_ميثود_سيجنينج_أساس` | `oauth2.SignatureMethod.signing_base` | دالة |
| `وث_2_سيرفير` | `oauth2.Server` | دالة |
| `وث_2_سيرفير_أضف_سيجناتور_ميثود` | `oauth2.Server.add_signature_method` | دالة |
| `وث_2_سيرفير_بويلد_اوثينتيكات_هيدير` | `oauth2.Server.build_authenticate_header` | دالة |
| `وث_2_سيرفير_فيريفي_ريكويست` | `oauth2.Server.verify_request` | دالة |
| `وث_2_كلينت` | `oauth2.Client` | دالة |
| `وث_2_كلينت_ريكويست` | `oauth2.Client.request` | دالة |
| `وث_2_كلينت_ضبط_سيجناتور_ميثود` | `oauth2.Client.set_signature_method` | دالة |
| `وث_2_كلينتس_سمتب_SMTP` | `oauth2.clients.smtp.SMTP` | دالة |
| `وث_2_كلينتس_سمتب_SMTP_اوثينتيكات` | `oauth2.clients.smtp.SMTP.authenticate` | دالة |
| `وث_2_كلينتس_يماب_IMAP4_SSL` | `oauth2.clients.imap.IMAP4_SSL` | دالة |
| `وث_2_كلينتس_يماب_IMAP4_SSL_اوثينتيكات` | `oauth2.clients.imap.IMAP4_SSL.authenticate` | دالة |
| `وث_2_كونسومير` | `oauth2.Consumer` | دالة |
| `وث_2_ميسينج_سيجناتور` | `oauth2.MissingSignature` | دالة |
| `وث_2_يسكاب` | `oauth2.escape` | دالة |
| `وث_2_HTTP_ميثود` | `oauth2.HTTP_METHOD` | ثابت |
| `وث_2_OAUTH_فيرسيون` | `oauth2.OAUTH_VERSION` | ثابت |
| `وث_2_PY3` | `oauth2.PY3` | ثابت |
| `وث_2_سيجناتور_ميثود_2` | `oauth2.SIGNATURE_METHOD` | ثابت |
