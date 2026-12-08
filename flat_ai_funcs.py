"""مولّد تلقائياً — مكتبة flat_ai لـ APL.

مكتبة flat_ai للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flat_ai، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAT_AI_FUNCS = {
    "فلات_ي_تراك_لم_كونفيجور_تسجيل": "flat_ai.trace_llm.configure_logging",
    "فلات_ي_تراك_لم_مي_افتح_AI": "flat_ai.trace_llm.MyOpenAI",
    "فلات_ي_تراك_لم_مي_افتح_AI_بوست": "flat_ai.trace_llm.MyOpenAI.post",
    "فلات_ي_تراك_لم_وبيني_تراك": "flat_ai.trace_llm.openai_trace",
    "فلات_ي_فلات_ي_فلات_AI": "flat_ai.flat_ai.FlatAI",
    "فلات_ي_فلات_ي_فلات_AI_أضف_كونتيكست": "flat_ai.flat_ai.FlatAI.add_context",
    "فلات_ي_فلات_ي_فلات_AI_احذف_فروم_كونتيكست": "flat_ai.flat_ai.FlatAI.delete_from_context",
    "فلات_ي_فلات_ي_فلات_AI_استدعاء_فونكتيون": "flat_ai.flat_ai.FlatAI.call_function",
    "فلات_ي_فلات_ي_فلات_AI_امسح_كونتيكست": "flat_ai.flat_ai.FlatAI.clear_context",
    "فلات_ي_فلات_ي_فلات_AI_بيك_ا_فونكتيون": "flat_ai.flat_ai.FlatAI.pick_a_function",
    "فلات_ي_فلات_ي_فلات_AI_جلب_تدفق": "flat_ai.flat_ai.FlatAI.get_stream",
    "فلات_ي_فلات_ي_فلات_AI_جلب_فونكتيونس": "flat_ai.flat_ai.FlatAI.get_functions",
    "فلات_ي_فلات_ي_فلات_AI_جلب_كود": "flat_ai.flat_ai.FlatAI.get_code",
    "فلات_ي_فلات_ي_فلات_AI_جلب_كود_اس_تدفق": "flat_ai.flat_ai.FlatAI.get_code_as_stream",
    "فلات_ي_فلات_ي_فلات_AI_جلب_نص": "flat_ai.flat_ai.FlatAI.get_string",
    "فلات_ي_فلات_ي_فلات_AI_جلب_وبجيكت": "flat_ai.flat_ai.FlatAI.get_object",
    "فلات_ي_فلات_ي_فلات_AI_جينيرات_وبجيكت": "flat_ai.flat_ai.FlatAI.generate_object",
    "فلات_ي_فلات_ي_فلات_AI_ضبط_كونتيكست": "flat_ai.flat_ai.FlatAI.set_context",
    "فلات_ي_فلات_ي_فلات_AI_كلاسيفي": "flat_ai.flat_ai.FlatAI.classify",
    "فلات_ي_فلات_ي_فلات_AI_هل_صحيح": "flat_ai.flat_ai.FlatAI.is_true",
    "فلات_ي_فونكتيون_هيلبيرس_إنشاء_وبيني_فونكتيون_ديسكريبتيون": "flat_ai.function_helpers.create_openai_function_description",
    "فلات_ي_فونكتيون_هيلبيرس_فونكتيون_استدعاء": "flat_ai.function_helpers.FunctionCall",
    "فلات_ي_فونكتيون_هيلبيرس_فونكتيون_استدعاء_فاليدات_ارجومينتس": "flat_ai.function_helpers.FunctionCall.validate_arguments",
    "فلات_ي_فونكتيون_هيلبيرس_فونكتيونس_إلى_استدعاء": "flat_ai.function_helpers.FunctionsToCall",
    "فلات_ي_كود_هيلبيرس_بيثون_كود_وبجيكت": "flat_ai.code_helpers.PythonCodeObject",
    "فلات_ي_كود_هيلبيرس_تدفق_مقطع": "flat_ai.code_helpers.StreamChunk",
}

FLAT_AI_CONSTS = {
    "فلات_ي_تراك_لم_وبيني_TRACE": "flat_ai.trace_llm.OPENAI_TRACE",
    "فلات_ي_فلات_ي_ينستروكتيون_ميساج": "flat_ai.flat_ai.INSTRUCTION_MESSAGE",
    "فلات_ي_كود_هيلبيرس_ينستروكتيون_ميساج": "flat_ai.code_helpers.INSTRUCTION_MESSAGE",
}

IMPORT_MODULES = ['flat_ai', 'flat_ai.code_helpers', 'flat_ai.flat_ai', 'flat_ai.function_helpers', 'flat_ai.trace_llm']
IMPORT_CHECK = r"(?<![\w.])(?:flat_ai)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAT_AI_HELP = [
    "# flat_ai - مكتبة flat_ai للغة APL",
]

_FLAT_AI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flat_ai_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAT_AI_CONSTS:
        return FLAT_AI_CONSTS[word]
    if word in FLAT_AI_FUNCS:
        return FLAT_AI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAT_AI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAT_AI_TOKEN.sub(_flat_ai_replace, text)
