"""مولّد تلقائياً — مكتبة drf_spectacular لـ APL.

مكتبة drf_spectacular للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية drf_spectacular، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DRF_SPECTACULAR_FUNCS = {
    "درف_سبيكتاكولار_أنواع_افتح_ابي_أنواع": "drf_spectacular.types.OpenApiTypes",
    "درف_سبيكتاكولار_ابس_سبيكتاكولار_إعداد": "drf_spectacular.apps.SpectacularConfig",
    "درف_سبيكتاكولار_ابس_سبيكتاكولار_إعداد_ريدي": "drf_spectacular.apps.SpectacularConfig.ready",
    "درف_سبيكتاكولار_تشيكس_ستشيما_تشيك": "drf_spectacular.checks.schema_check",
    "درف_سبيكتاكولار_دريناج_أضف_تراك_ميساج": "drf_spectacular.drainage.add_trace_message",
    "درف_سبيكتاكولار_دريناج_جلب_عرض_ميثود_ناميس": "drf_spectacular.drainage.get_view_method_names",
    "درف_سبيكتاكولار_دريناج_جلب_وفيريد": "drf_spectacular.drainage.get_override",
    "درف_سبيكتاكولار_دريناج_جينيراتور_إحصاءات": "drf_spectacular.drainage.GeneratorStats",
    "درف_سبيكتاكولار_دريناج_جينيراتور_إحصاءات_ريسيت": "drf_spectacular.drainage.GeneratorStats.reset",
    "درف_سبيكتاكولار_دريناج_جينيراتور_إحصاءات_سيلينك": "drf_spectacular.drainage.GeneratorStats.silence",
    "درف_سبيكتاكولار_دريناج_جينيراتور_إحصاءات_يميت": "drf_spectacular.drainage.GeneratorStats.emit",
    "درف_سبيكتاكولار_دريناج_جينيراتور_إحصاءات_يميت_سوماري": "drf_spectacular.drainage.GeneratorStats.emit_summary",
    "درف_سبيكتاكولار_دريناج_جينيراتور_إحصاءات_ينابل_تراك_لينينو": "drf_spectacular.drainage.GeneratorStats.enable_trace_lineno",
    "درف_سبيكتاكولار_دريناج_جينيراتور_إحصاءات_ينابل_كولور": "drf_spectacular.drainage.GeneratorStats.enable_color",
    "درف_سبيكتاكولار_دريناج_خطأ": "drf_spectacular.drainage.error",
    "درف_سبيكتاكولار_دريناج_ذاكرة_مؤقتة": "drf_spectacular.drainage.cache",
    "درف_سبيكتاكولار_دريناج_ريسيت_جينيراتور_إحصاءات": "drf_spectacular.drainage.reset_generator_stats",
    "درف_سبيكتاكولار_دريناج_ضبط_وفيريد": "drf_spectacular.drainage.set_override",
    "درف_سبيكتاكولار_دريناج_وارن": "drf_spectacular.drainage.warn",
    "درف_سبيكتاكولار_دريناج_يسولات_عرض_ميثود": "drf_spectacular.drainage.isolate_view_method",
    "درف_سبيكتاكولار_دريناج_يملك_وفيريد": "drf_spectacular.drainage.has_override",
    "درف_سبيكتاكولار_فاليداتيون_فاليدات_ستشيما": "drf_spectacular.validation.validate_schema",
    "درف_سبيكتاكولار_كونتريب_دجانجوريستفراميورك_كاميل_كاس_كاميليز_سيرياليزير_فيلدس": "drf_spectacular.contrib.djangorestframework_camel_case.camelize_serializer_fields",
    "درف_سبيكتاكولار_هيلبيرس_فورسيد_سينجولار_سيرياليزير": "drf_spectacular.helpers.forced_singular_serializer",
    "درف_سبيكتاكولار_هيلبيرس_كسول_سيرياليزير": "drf_spectacular.helpers.lazy_serializer",
    "درف_سبيكتاكولار_وتيلس_افتح_ابي_باراميتير": "drf_spectacular.utils.OpenApiParameter",
    "درف_سبيكتاكولار_وتيلس_افتح_ابي_رد_نداء": "drf_spectacular.utils.OpenApiCallback",
    "درف_سبيكتاكولار_وتيلس_افتح_ابي_ريسبونس": "drf_spectacular.utils.OpenApiResponse",
    "درف_سبيكتاكولار_وتيلس_افتح_ابي_ريكويست": "drf_spectacular.utils.OpenApiRequest",
    "درف_سبيكتاكولار_وتيلس_افتح_ابي_ستشيما_أساس": "drf_spectacular.utils.OpenApiSchemaBase",
    "درف_سبيكتاكولار_وتيلس_افتح_ابي_ويبهوك": "drf_spectacular.utils.OpenApiWebhook",
    "درف_سبيكتاكولار_وتيلس_افتح_ابي_يكسامبل": "drf_spectacular.utils.OpenApiExample",
    "درف_سبيكتاكولار_وتيلس_بوليمورفيك_بروكسي_سيرياليزير": "drf_spectacular.utils.PolymorphicProxySerializer",
    "درف_سبيكتاكولار_وتيلس_بوليمورفيك_بروكسي_سيرياليزير_إلى_ريبريسينتاتيون": "drf_spectacular.utils.PolymorphicProxySerializer.to_representation",
    "درف_سبيكتاكولار_وتيلس_بوليمورفيك_بروكسي_سيرياليزير_إلى_ينتيرنال_قيمة": "drf_spectacular.utils.PolymorphicProxySerializer.to_internal_value",
    "درف_سبيكتاكولار_وتيلس_مدّد_ستشيما": "drf_spectacular.utils.extend_schema",
    "درف_سبيكتاكولار_وتيلس_مدّد_ستشيما_سيرياليزير": "drf_spectacular.utils.extend_schema_serializer",
    "درف_سبيكتاكولار_وتيلس_مدّد_ستشيما_عرض": "drf_spectacular.utils.extend_schema_view",
    "درف_سبيكتاكولار_وتيلس_مدّد_ستشيما_فيلد": "drf_spectacular.utils.extend_schema_field",
    "درف_سبيكتاكولار_وتيلس_ينلين_سيرياليزير": "drf_spectacular.utils.inline_serializer",
}

DRF_SPECTACULAR_CONSTS = {
    "درف_سبيكتاكولار_وتيلس_افتح_ابي_باراميتير_PATH": "drf_spectacular.utils.OpenApiParameter.PATH",
    "درف_سبيكتاكولار_وتيلس_افتح_ابي_باراميتير_QUERY": "drf_spectacular.utils.OpenApiParameter.QUERY",
    "درف_سبيكتاكولار_وتيلس_افتح_ابي_باراميتير_كوكي": "drf_spectacular.utils.OpenApiParameter.COOKIE",
    "درف_سبيكتاكولار_وتيلس_افتح_ابي_باراميتير_هيدير": "drf_spectacular.utils.OpenApiParameter.HEADER",
}

IMPORT_MODULES = ['drf_spectacular', 'drf_spectacular.apps', 'drf_spectacular.checks', 'drf_spectacular.contrib.djangorestframework_camel_case', 'drf_spectacular.drainage', 'drf_spectacular.helpers', 'drf_spectacular.types', 'drf_spectacular.utils', 'drf_spectacular.validation']
IMPORT_CHECK = r"(?<![\w.])(?:drf_spectacular)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DRF_SPECTACULAR_HELP = [
    "# drf_spectacular - مكتبة drf_spectacular للغة APL",
]

_DRF_SPECTACULAR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _drf_spectacular_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DRF_SPECTACULAR_CONSTS:
        return DRF_SPECTACULAR_CONSTS[word]
    if word in DRF_SPECTACULAR_FUNCS:
        return DRF_SPECTACULAR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DRF_SPECTACULAR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DRF_SPECTACULAR_TOKEN.sub(_drf_spectacular_replace, text)
