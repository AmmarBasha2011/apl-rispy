Last updated: 2026-12-07

# مكتبة rispy للغة APL

مكتبة rispy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rispy`.

## التثبيت

```
عمار مكتبة تحميل rispy
```

أو من داخل مشروعك:

```apl
استورد rispy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rispy`، فلازم تكون متسطبة:

```
pip install rispy
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 20، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريسبي_بارسير_التالي_سطر` | `rispy.parser.NextLine` | دالة |
| `ريسبي_بارسير_بارس_خطأ` | `rispy.parser.ParseError` | دالة |
| `ريسبي_بارسير_حمّل` | `rispy.parser.load` | دالة |
| `ريسبي_بارسير_ريس_بارسير` | `rispy.parser.RisParser` | دالة |
| `ريسبي_بارسير_ريس_بارسير_بارس` | `rispy.parser.RisParser.parse` | دالة |
| `ريسبي_بارسير_ريس_بارسير_بارس_أسطر` | `rispy.parser.RisParser.parse_lines` | دالة |
| `ريسبي_بارسير_ريس_بارسير_بارس_سطر` | `rispy.parser.RisParser.parse_line` | دالة |
| `ريسبي_بارسير_لودس` | `rispy.parser.loads` | دالة |
| `ريسبي_بارسير_وك_بارسير` | `rispy.parser.WokParser` | دالة |
| `ريسبي_بارسير_وك_بارسير_بارس_سطر` | `rispy.parser.WokParser.parse_line` | دالة |
| `ريسبي_وتيلس_كونفيرت_ريفيرينك_أنواع` | `rispy.utils.convert_reference_types` | دالة |
| `ريسبي_وتيلس_ينفيرت_ديكتيوناري` | `rispy.utils.invert_dictionary` | دالة |
| `ريسبي_وريتير_أساس_وريتير` | `rispy.writer.BaseWriter` | دالة |
| `ريسبي_وريتير_أساس_وريتير_ضبط_هيدير` | `rispy.writer.BaseWriter.set_header` | دالة |
| `ريسبي_وريتير_أساس_وريتير_فورمات_أسطر` | `rispy.writer.BaseWriter.format_lines` | دالة |
| `ريسبي_وريتير_أساس_وريتير_فورماتس` | `rispy.writer.BaseWriter.formats` | دالة |
| `ريسبي_وريتير_دومبس` | `rispy.writer.dumps` | دالة |
| `ريسبي_وريتير_ريس_وريتير` | `rispy.writer.RisWriter` | دالة |
| `ريسبي_وريتير_ريس_وريتير_ضبط_هيدير` | `rispy.writer.RisWriter.set_header` | دالة |
| `ريسبي_وريتير_فرّغ` | `rispy.writer.dump` | دالة |
| `ريسبي_بارسير_ريس_بارسير_END_TAG` | `rispy.parser.RisParser.END_TAG` | ثابت |
| `ريسبي_بارسير_ريس_بارسير_START_TAG` | `rispy.parser.RisParser.START_TAG` | ثابت |
| `ريسبي_بارسير_ريس_بارسير_افتراضي_نيولين` | `rispy.parser.RisParser.DEFAULT_NEWLINE` | ثابت |
| `ريسبي_بارسير_ريس_بارسير_ونكنون_TAG` | `rispy.parser.RisParser.UNKNOWN_TAG` | ثابت |
| `ريسبي_بارسير_وك_بارسير_START_TAG` | `rispy.parser.WokParser.START_TAG` | ثابت |
| `ريسبي_وريتير_أساس_وريتير_END_TAG` | `rispy.writer.BaseWriter.END_TAG` | ثابت |
| `ريسبي_وريتير_أساس_وريتير_افتراضي_ريفيرينك_TYPE` | `rispy.writer.BaseWriter.DEFAULT_REFERENCE_TYPE` | ثابت |
| `ريسبي_وريتير_أساس_وريتير_ريفيرينك_TYPE_KEY` | `rispy.writer.BaseWriter.REFERENCE_TYPE_KEY` | ثابت |
| `ريسبي_وريتير_أساس_وريتير_سيباراتور` | `rispy.writer.BaseWriter.SEPARATOR` | ثابت |
| `ريسبي_وريتير_أساس_وريتير_نيولين` | `rispy.writer.BaseWriter.NEWLINE` | ثابت |
| `ريسبي_وريتير_أساس_وريتير_ونكنون_TAG` | `rispy.writer.BaseWriter.UNKNOWN_TAG` | ثابت |
| `ريسبي_وريتير_ريس_وريتير_START_TAG` | `rispy.writer.RisWriter.START_TAG` | ثابت |
| `ريسبي_وريتير_ريس_وريتير_باتيرن` | `rispy.writer.RisWriter.PATTERN` | ثابت |
