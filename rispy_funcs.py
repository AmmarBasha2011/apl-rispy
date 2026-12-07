"""مولّد تلقائياً — مكتبة rispy لـ APL.

مكتبة rispy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rispy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RISPY_FUNCS = {
    "ريسبي_بارسير_التالي_سطر": "rispy.parser.NextLine",
    "ريسبي_بارسير_بارس_خطأ": "rispy.parser.ParseError",
    "ريسبي_بارسير_حمّل": "rispy.parser.load",
    "ريسبي_بارسير_ريس_بارسير": "rispy.parser.RisParser",
    "ريسبي_بارسير_ريس_بارسير_بارس": "rispy.parser.RisParser.parse",
    "ريسبي_بارسير_ريس_بارسير_بارس_أسطر": "rispy.parser.RisParser.parse_lines",
    "ريسبي_بارسير_ريس_بارسير_بارس_سطر": "rispy.parser.RisParser.parse_line",
    "ريسبي_بارسير_لودس": "rispy.parser.loads",
    "ريسبي_بارسير_وك_بارسير": "rispy.parser.WokParser",
    "ريسبي_بارسير_وك_بارسير_بارس_سطر": "rispy.parser.WokParser.parse_line",
    "ريسبي_وتيلس_كونفيرت_ريفيرينك_أنواع": "rispy.utils.convert_reference_types",
    "ريسبي_وتيلس_ينفيرت_ديكتيوناري": "rispy.utils.invert_dictionary",
    "ريسبي_وريتير_أساس_وريتير": "rispy.writer.BaseWriter",
    "ريسبي_وريتير_أساس_وريتير_ضبط_هيدير": "rispy.writer.BaseWriter.set_header",
    "ريسبي_وريتير_أساس_وريتير_فورمات_أسطر": "rispy.writer.BaseWriter.format_lines",
    "ريسبي_وريتير_أساس_وريتير_فورماتس": "rispy.writer.BaseWriter.formats",
    "ريسبي_وريتير_دومبس": "rispy.writer.dumps",
    "ريسبي_وريتير_ريس_وريتير": "rispy.writer.RisWriter",
    "ريسبي_وريتير_ريس_وريتير_ضبط_هيدير": "rispy.writer.RisWriter.set_header",
    "ريسبي_وريتير_فرّغ": "rispy.writer.dump",
}

RISPY_CONSTS = {
    "ريسبي_بارسير_ريس_بارسير_END_TAG": "rispy.parser.RisParser.END_TAG",
    "ريسبي_بارسير_ريس_بارسير_START_TAG": "rispy.parser.RisParser.START_TAG",
    "ريسبي_بارسير_ريس_بارسير_افتراضي_نيولين": "rispy.parser.RisParser.DEFAULT_NEWLINE",
    "ريسبي_بارسير_ريس_بارسير_ونكنون_TAG": "rispy.parser.RisParser.UNKNOWN_TAG",
    "ريسبي_بارسير_وك_بارسير_START_TAG": "rispy.parser.WokParser.START_TAG",
    "ريسبي_وريتير_أساس_وريتير_END_TAG": "rispy.writer.BaseWriter.END_TAG",
    "ريسبي_وريتير_أساس_وريتير_افتراضي_ريفيرينك_TYPE": "rispy.writer.BaseWriter.DEFAULT_REFERENCE_TYPE",
    "ريسبي_وريتير_أساس_وريتير_ريفيرينك_TYPE_KEY": "rispy.writer.BaseWriter.REFERENCE_TYPE_KEY",
    "ريسبي_وريتير_أساس_وريتير_سيباراتور": "rispy.writer.BaseWriter.SEPARATOR",
    "ريسبي_وريتير_أساس_وريتير_نيولين": "rispy.writer.BaseWriter.NEWLINE",
    "ريسبي_وريتير_أساس_وريتير_ونكنون_TAG": "rispy.writer.BaseWriter.UNKNOWN_TAG",
    "ريسبي_وريتير_ريس_وريتير_START_TAG": "rispy.writer.RisWriter.START_TAG",
    "ريسبي_وريتير_ريس_وريتير_باتيرن": "rispy.writer.RisWriter.PATTERN",
}

IMPORT_MODULES = ['rispy', 'rispy.parser', 'rispy.utils', 'rispy.writer']
IMPORT_CHECK = r"(?<![\w.])(?:rispy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RISPY_HELP = [
    "# rispy - مكتبة rispy للغة APL",
]

_RISPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rispy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RISPY_CONSTS:
        return RISPY_CONSTS[word]
    if word in RISPY_FUNCS:
        return RISPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RISPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RISPY_TOKEN.sub(_rispy_replace, text)
