"""مولّد تلقائياً — مكتبة plantuml_markdown لـ APL.

مكتبة plantuml_markdown للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية plantuml_markdown، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLANTUML_MARKDOWN_FUNCS = {
    "بلانتومل_ماركدون_بلانتومل_ماركدون_بلانت_UML_بريبروسيسور": "plantuml_markdown.plantuml_markdown.PlantUMLPreprocessor",
    "بلانتومل_ماركدون_بلانتومل_ماركدون_بلانت_UML_بريبروسيسور_شغّل": "plantuml_markdown.plantuml_markdown.PlantUMLPreprocessor.run",
    "بلانتومل_ماركدون_بلانتومل_ماركدون_بلانت_UML_ماركدون_يكستينسيون": "plantuml_markdown.plantuml_markdown.PlantUMLMarkdownExtension",
    "بلانتومل_ماركدون_بلانتومل_ماركدون_بلانت_UML_ماركدون_يكستينسيون_مدّد_ماركدون": "plantuml_markdown.plantuml_markdown.PlantUMLMarkdownExtension.extendMarkdown",
    "بلانتومل_ماركدون_بلانتومل_ماركدون_بلانت_UML_ينكلودير": "plantuml_markdown.plantuml_markdown.PlantUMLIncluder",
    "بلانتومل_ماركدون_بلانتومل_ماركدون_بلانت_UML_ينكلودير_اقرأ_ملف": "plantuml_markdown.plantuml_markdown.PlantUMLIncluder.readFile",
    "بلانتومل_ماركدون_بلانتومل_ماركدون_ماك_يكستينسيون": "plantuml_markdown.plantuml_markdown.makeExtension",
}

PLANTUML_MARKDOWN_CONSTS = {
    "بلانتومل_ماركدون_بلانتومل_ماركدون_PIPE": "plantuml_markdown.plantuml_markdown.PIPE",
}

IMPORT_MODULES = ['plantuml_markdown', 'plantuml_markdown.plantuml_markdown']
IMPORT_CHECK = r"(?<![\w.])(?:plantuml_markdown)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLANTUML_MARKDOWN_HELP = [
    "# plantuml_markdown - مكتبة plantuml_markdown للغة APL",
]

_PLANTUML_MARKDOWN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _plantuml_markdown_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLANTUML_MARKDOWN_CONSTS:
        return PLANTUML_MARKDOWN_CONSTS[word]
    if word in PLANTUML_MARKDOWN_FUNCS:
        return PLANTUML_MARKDOWN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLANTUML_MARKDOWN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLANTUML_MARKDOWN_TOKEN.sub(_plantuml_markdown_replace, text)
