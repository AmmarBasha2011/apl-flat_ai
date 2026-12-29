Last updated: 2026-12-08

# مكتبة flat_ai للغة APL

مكتبة flat_ai للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `flat_ai`.

## التثبيت

```
عمار مكتبة تحميل flat_ai
```

أو من داخل مشروعك:

```apl
استورد flat_ai
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `flat_ai`، فلازم تكون متسطبة:

```
pip install flat-ai
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 26، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فلات_ي_تراك_لم_كونفيجور_تسجيل` | `flat_ai.trace_llm.configure_logging` | دالة |
| `فلات_ي_تراك_لم_مي_افتح_AI` | `flat_ai.trace_llm.MyOpenAI` | دالة |
| `فلات_ي_تراك_لم_مي_افتح_AI_بوست` | `flat_ai.trace_llm.MyOpenAI.post` | دالة |
| `فلات_ي_تراك_لم_وبيني_تراك` | `flat_ai.trace_llm.openai_trace` | دالة |
| `فلات_ي_فلات_ي_فلات_AI` | `flat_ai.flat_ai.FlatAI` | دالة |
| `فلات_ي_فلات_ي_فلات_AI_أضف_كونتيكست` | `flat_ai.flat_ai.FlatAI.add_context` | دالة |
| `فلات_ي_فلات_ي_فلات_AI_احذف_فروم_كونتيكست` | `flat_ai.flat_ai.FlatAI.delete_from_context` | دالة |
| `فلات_ي_فلات_ي_فلات_AI_استدعاء_فونكتيون` | `flat_ai.flat_ai.FlatAI.call_function` | دالة |
| `فلات_ي_فلات_ي_فلات_AI_امسح_كونتيكست` | `flat_ai.flat_ai.FlatAI.clear_context` | دالة |
| `فلات_ي_فلات_ي_فلات_AI_بيك_ا_فونكتيون` | `flat_ai.flat_ai.FlatAI.pick_a_function` | دالة |
| `فلات_ي_فلات_ي_فلات_AI_جلب_تدفق` | `flat_ai.flat_ai.FlatAI.get_stream` | دالة |
| `فلات_ي_فلات_ي_فلات_AI_جلب_فونكتيونس` | `flat_ai.flat_ai.FlatAI.get_functions` | دالة |
| `فلات_ي_فلات_ي_فلات_AI_جلب_كود` | `flat_ai.flat_ai.FlatAI.get_code` | دالة |
| `فلات_ي_فلات_ي_فلات_AI_جلب_كود_اس_تدفق` | `flat_ai.flat_ai.FlatAI.get_code_as_stream` | دالة |
| `فلات_ي_فلات_ي_فلات_AI_جلب_نص` | `flat_ai.flat_ai.FlatAI.get_string` | دالة |
| `فلات_ي_فلات_ي_فلات_AI_جلب_وبجيكت` | `flat_ai.flat_ai.FlatAI.get_object` | دالة |
| `فلات_ي_فلات_ي_فلات_AI_جينيرات_وبجيكت` | `flat_ai.flat_ai.FlatAI.generate_object` | دالة |
| `فلات_ي_فلات_ي_فلات_AI_ضبط_كونتيكست` | `flat_ai.flat_ai.FlatAI.set_context` | دالة |
| `فلات_ي_فلات_ي_فلات_AI_كلاسيفي` | `flat_ai.flat_ai.FlatAI.classify` | دالة |
| `فلات_ي_فلات_ي_فلات_AI_هل_صحيح` | `flat_ai.flat_ai.FlatAI.is_true` | دالة |
| `فلات_ي_فونكتيون_هيلبيرس_إنشاء_وبيني_فونكتيون_ديسكريبتيون` | `flat_ai.function_helpers.create_openai_function_description` | دالة |
| `فلات_ي_فونكتيون_هيلبيرس_فونكتيون_استدعاء` | `flat_ai.function_helpers.FunctionCall` | دالة |
| `فلات_ي_فونكتيون_هيلبيرس_فونكتيون_استدعاء_فاليدات_ارجومينتس` | `flat_ai.function_helpers.FunctionCall.validate_arguments` | دالة |
| `فلات_ي_فونكتيون_هيلبيرس_فونكتيونس_إلى_استدعاء` | `flat_ai.function_helpers.FunctionsToCall` | دالة |
| `فلات_ي_كود_هيلبيرس_بيثون_كود_وبجيكت` | `flat_ai.code_helpers.PythonCodeObject` | دالة |
| `فلات_ي_كود_هيلبيرس_تدفق_مقطع` | `flat_ai.code_helpers.StreamChunk` | دالة |
| `فلات_ي_تراك_لم_وبيني_TRACE` | `flat_ai.trace_llm.OPENAI_TRACE` | ثابت |
| `فلات_ي_فلات_ي_ينستروكتيون_ميساج` | `flat_ai.flat_ai.INSTRUCTION_MESSAGE` | ثابت |
| `فلات_ي_كود_هيلبيرس_ينستروكتيون_ميساج` | `flat_ai.code_helpers.INSTRUCTION_MESSAGE` | ثابت |
