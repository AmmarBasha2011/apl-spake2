Last updated: 2026-12-04

# مكتبة spake2 للغة APL

مكتبة spake2 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `spake2`.

## التثبيت

```
عمار مكتبة تحميل spake2
```

أو من داخل مشروعك:

```apl
استورد spake2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `spake2`، فلازم تكون متسطبة:

```
pip install spake2
```

## الكلمات اللي بتضيفها

**76 عنصراً عربياً** (الدوال: 73، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سباك_2_جراوبس_باسورد_إلى_سكالار` | `spake2.groups.password_to_scalar` | دالة |
| `سباك_2_جراوبس_يكسباند_اربيتراري_يليمينت_سيد` | `spake2.groups.expand_arbitrary_element_seed` | دالة |
| `سباك_2_جراوبس_يكسباند_باسورد` | `spake2.groups.expand_password` | دالة |
| `سباك_2_جراوبس_ينتيجير_جمّع` | `spake2.groups.IntegerGroup` | دالة |
| `سباك_2_جراوبس_ينتيجير_جمّع_اربيتراري_يليمينت` | `spake2.groups.IntegerGroup.arbitrary_element` | دالة |
| `سباك_2_جراوبس_ينتيجير_جمّع_باسورد_إلى_سكالار` | `spake2.groups.IntegerGroup.password_to_scalar` | دالة |
| `سباك_2_جراوبس_ينتيجير_جمّع_بايتات_إلى_سكالار` | `spake2.groups.IntegerGroup.bytes_to_scalar` | دالة |
| `سباك_2_جراوبس_ينتيجير_جمّع_بايتات_إلى_يليمينت` | `spake2.groups.IntegerGroup.bytes_to_element` | دالة |
| `سباك_2_جراوبس_ينتيجير_جمّع_سكالار_إلى_بايتات` | `spake2.groups.IntegerGroup.scalar_to_bytes` | دالة |
| `سباك_2_جراوبس_ينتيجير_جمّع_عشوائي_سكالار` | `spake2.groups.IntegerGroup.random_scalar` | دالة |
| `سباك_2_جراوبس_ينتيجير_جمّع_وردير` | `spake2.groups.IntegerGroup.order` | دالة |
| `سباك_2_سباك_2_SPAKE_خطأ` | `spake2.spake2.SPAKEError` | دالة |
| `سباك_2_سباك_2_ريفليكتيون_ثوارتيد` | `spake2.spake2.ReflectionThwarted` | دالة |
| `سباك_2_سباك_2_سباكي2_A` | `spake2.spake2.SPAKE2_A` | دالة |
| `سباك_2_سباك_2_سباكي2_A_X_مسج` | `spake2.spake2.SPAKE2_A.X_msg` | دالة |
| `سباك_2_سباك_2_سباكي2_A_Y_مسج` | `spake2.spake2.SPAKE2_A.Y_msg` | دالة |
| `سباك_2_سباك_2_سباكي2_A_مي_بليندينج` | `spake2.spake2.SPAKE2_A.my_blinding` | دالة |
| `سباك_2_سباك_2_سباكي2_A_مي_ونبليندينج` | `spake2.spake2.SPAKE2_A.my_unblinding` | دالة |
| `سباك_2_سباك_2_سباكي2_B` | `spake2.spake2.SPAKE2_B` | دالة |
| `سباك_2_سباك_2_سباكي2_B_X_مسج` | `spake2.spake2.SPAKE2_B.X_msg` | دالة |
| `سباك_2_سباك_2_سباكي2_B_Y_مسج` | `spake2.spake2.SPAKE2_B.Y_msg` | دالة |
| `سباك_2_سباك_2_سباكي2_B_مي_بليندينج` | `spake2.spake2.SPAKE2_B.my_blinding` | دالة |
| `سباك_2_سباك_2_سباكي2_B_مي_ونبليندينج` | `spake2.spake2.SPAKE2_B.my_unblinding` | دالة |
| `سباك_2_سباك_2_سباكي2_متماثل` | `spake2.spake2.SPAKE2_Symmetric` | دالة |
| `سباك_2_سباك_2_سباكي2_متماثل_مي_بليندينج` | `spake2.spake2.SPAKE2_Symmetric.my_blinding` | دالة |
| `سباك_2_سباك_2_سباكي2_متماثل_مي_ونبليندينج` | `spake2.spake2.SPAKE2_Symmetric.my_unblinding` | دالة |
| `سباك_2_سباك_2_سباكي2_متماثل_هاش_بارامس` | `spake2.spake2.SPAKE2_Symmetric.hash_params` | دالة |
| `سباك_2_سباك_2_سيرياليزيد_تو_يرلي` | `spake2.spake2.SerializedTooEarly` | دالة |
| `سباك_2_سباك_2_فقط_استدعاء_بدء_ونك` | `spake2.spake2.OnlyCallStartOnce` | دالة |
| `سباك_2_سباك_2_فقط_استدعاء_فينيش_ونك` | `spake2.spake2.OnlyCallFinishOnce` | دالة |
| `سباك_2_سباك_2_فيناليز_سباكي2` | `spake2.spake2.finalize_SPAKE2` | دالة |
| `سباك_2_سباك_2_فيناليز_سباكي2_متماثل` | `spake2.spake2.finalize_SPAKE2_symmetric` | دالة |
| `سباك_2_سباك_2_ورونج_جمّع_خطأ` | `spake2.spake2.WrongGroupError` | دالة |
| `سباك_2_سباك_2_ورونج_سيد_سيرياليزيد` | `spake2.spake2.WrongSideSerialized` | دالة |
| `سباك_2_سباك_2_وف_سيديس` | `spake2.spake2.OffSides` | دالة |
| `سباك_2_وتيل_بايتات_إلى_رقم` | `spake2.util.bytes_to_number` | دالة |
| `سباك_2_وتيل_جينيرات_ماسك` | `spake2.util.generate_mask` | دالة |
| `سباك_2_وتيل_حجم_بايتات` | `spake2.util.size_bytes` | دالة |
| `سباك_2_وتيل_حجم_بيتس` | `spake2.util.size_bits` | دالة |
| `سباك_2_وتيل_رقم_إلى_بايتات` | `spake2.util.number_to_bytes` | دالة |
| `سباك_2_وتيل_عشوائي_قائمة_من_ينتس` | `spake2.util.random_list_of_ints` | دالة |
| `سباك_2_وتيل_قائمة_من_ينتس_إلى_رقم` | `spake2.util.list_of_ints_to_number` | دالة |
| `سباك_2_وتيل_ماسك_قائمة_من_ينتس` | `spake2.util.mask_list_of_ints` | دالة |
| `سباك_2_وتيل_ونبياسيد_راندرانج` | `spake2.util.unbiased_randrange` | دالة |
| `سباك_2_يد_25519_باسيك_أضف_يليمينتس` | `spake2.ed25519_basic.add_elements` | دالة |
| `سباك_2_يد_25519_باسيك_اربيتراري_يليمينت` | `spake2.ed25519_basic.arbitrary_element` | دالة |
| `سباك_2_يد_25519_باسيك_بايتات_إلى_سكالار` | `spake2.ed25519_basic.bytes_to_scalar` | دالة |
| `سباك_2_يد_25519_باسيك_بايتات_إلى_كلامبيد_سكالار` | `spake2.ed25519_basic.bytes_to_clamped_scalar` | دالة |
| `سباك_2_يد_25519_باسيك_بايتات_إلى_ونكنون_جمّع_يليمينت` | `spake2.ed25519_basic.bytes_to_unknown_group_element` | دالة |
| `سباك_2_يد_25519_باسيك_بايتات_إلى_يليمينت` | `spake2.ed25519_basic.bytes_to_element` | دالة |
| `سباك_2_يد_25519_باسيك_داوبل_يليمينت` | `spake2.ed25519_basic.double_element` | دالة |
| `سباك_2_يد_25519_باسيك_ديكوديبوينت` | `spake2.ed25519_basic.decodepoint` | دالة |
| `سباك_2_يد_25519_باسيك_سكالار_إلى_بايتات` | `spake2.ed25519_basic.scalar_to_bytes` | دالة |
| `سباك_2_يد_25519_باسيك_سكالارمولت_يليمينت` | `spake2.ed25519_basic.scalarmult_element` | دالة |
| `سباك_2_يد_25519_باسيك_سكالارمولت_يليمينت_ساف_سلو` | `spake2.ed25519_basic.scalarmult_element_safe_slow` | دالة |
| `سباك_2_يد_25519_باسيك_عشوائي_سكالار` | `spake2.ed25519_basic.random_scalar` | دالة |
| `سباك_2_يد_25519_باسيك_كسريكوفير` | `spake2.ed25519_basic.xrecover` | دالة |
| `سباك_2_يد_25519_باسيك_كسفورم_افين_إلى_يكستينديد` | `spake2.ed25519_basic.xform_affine_to_extended` | دالة |
| `سباك_2_يد_25519_باسيك_كسفورم_يكستينديد_إلى_افين` | `spake2.ed25519_basic.xform_extended_to_affine` | دالة |
| `سباك_2_يد_25519_باسيك_نوت_عند_كورف` | `spake2.ed25519_basic.NotOnCurve` | دالة |
| `سباك_2_يد_25519_باسيك_هل_يكستينديد_زيرو` | `spake2.ed25519_basic.is_extended_zero` | دالة |
| `سباك_2_يد_25519_باسيك_يسونكورف` | `spake2.ed25519_basic.isoncurve` | دالة |
| `سباك_2_يد_25519_باسيك_يليمينت` | `spake2.ed25519_basic.Element` | دالة |
| `سباك_2_يد_25519_باسيك_يليمينت_أضف` | `spake2.ed25519_basic.Element.add` | دالة |
| `سباك_2_يد_25519_باسيك_يليمينت_سكالارمولت` | `spake2.ed25519_basic.Element.scalarmult` | دالة |
| `سباك_2_يد_25519_باسيك_يليمينت_سوبتراكت` | `spake2.ed25519_basic.Element.subtract` | دالة |
| `سباك_2_يد_25519_باسيك_يليمينت_من_ونكنون_جمّع` | `spake2.ed25519_basic.ElementOfUnknownGroup` | دالة |
| `سباك_2_يد_25519_باسيك_يليمينت_من_ونكنون_جمّع_أضف` | `spake2.ed25519_basic.ElementOfUnknownGroup.add` | دالة |
| `سباك_2_يد_25519_باسيك_يليمينت_من_ونكنون_جمّع_إلى_بايتات` | `spake2.ed25519_basic.ElementOfUnknownGroup.to_bytes` | دالة |
| `سباك_2_يد_25519_باسيك_يليمينت_من_ونكنون_جمّع_سكالارمولت` | `spake2.ed25519_basic.ElementOfUnknownGroup.scalarmult` | دالة |
| `سباك_2_يد_25519_باسيك_يليمينت_نيجات` | `spake2.ed25519_basic.Element.negate` | دالة |
| `سباك_2_يد_25519_باسيك_ينف` | `spake2.ed25519_basic.inv` | دالة |
| `سباك_2_يد_25519_باسيك_ينكوديبوينت` | `spake2.ed25519_basic.encodepoint` | دالة |
| `سباك_2_يد_25519_باسيك_I` | `spake2.ed25519_basic.I` | ثابت |
| `سباك_2_يد_25519_باسيك_L` | `spake2.ed25519_basic.L` | ثابت |
| `سباك_2_يد_25519_باسيك_Q` | `spake2.ed25519_basic.Q` | ثابت |
