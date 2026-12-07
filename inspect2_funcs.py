"""مولّد تلقائياً — مكتبة inspect2 لـ APL.

مكتبة inspect2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية inspect2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INSPECT2_FUNCS = {
    "ينسبيكت_2_اتريبوت": "inspect2.Attribute",
    "ينسبيكت_2_ارج_سبيك": "inspect2.ArgSpec",
    "ينسبيكت_2_ارج_معلومات": "inspect2.ArgInfo",
    "ينسبيكت_2_ارجومينتس": "inspect2.Arguments",
    "ينسبيكت_2_باراميتير": "inspect2.Parameter",
    "ينسبيكت_2_باراميتير_ريبلاك": "inspect2.Parameter.replace",
    "ينسبيكت_2_باوند_ارجومينتس": "inspect2.BoundArguments",
    "ينسبيكت_2_باوند_ارجومينتس_ابلي_ديفاولتس": "inspect2.BoundArguments.apply_defaults",
    "ينسبيكت_2_بلوك_فيندير": "inspect2.BlockFinder",
    "ينسبيكت_2_بلوك_فيندير_توكينيتير": "inspect2.BlockFinder.tokeneater",
    "ينسبيكت_2_تراسيباك": "inspect2.Traceback",
    "ينسبيكت_2_تراك": "inspect2.trace",
    "ينسبيكت_2_جيتابسفيل": "inspect2.getabsfile",
    "ينسبيكت_2_جيتاتر_ستاتيك": "inspect2.getattr_static",
    "ينسبيكت_2_جيتارجس": "inspect2.getargs",
    "ينسبيكت_2_جيتارجسبيك": "inspect2.getargspec",
    "ينسبيكت_2_جيتارجفالويس": "inspect2.getargvalues",
    "ينسبيكت_2_جيتاوتيرفراميس": "inspect2.getouterframes",
    "ينسبيكت_2_جيتبلوك": "inspect2.getblock",
    "ينسبيكت_2_جيتجينيراتورستات": "inspect2.getgeneratorstate",
    "ينسبيكت_2_جيتجينيراتورلوكالس": "inspect2.getgeneratorlocals",
    "ينسبيكت_2_جيتدوك": "inspect2.getdoc",
    "ينسبيكت_2_جيتساورسيفيل": "inspect2.getsourcefile",
    "ينسبيكت_2_جيتساورسيلينيس": "inspect2.getsourcelines",
    "ينسبيكت_2_جيتساورك": "inspect2.getsource",
    "ينسبيكت_2_جيتفرامينفو": "inspect2.getframeinfo",
    "ينسبيكت_2_جيتفولارجسبيك": "inspect2.getfullargspec",
    "ينسبيكت_2_جيتفيل": "inspect2.getfile",
    "ينسبيكت_2_جيتكالارجس": "inspect2.getcallargs",
    "ينسبيكت_2_جيتكلاستري": "inspect2.getclasstree",
    "ينسبيكت_2_جيتكلوسوريفارس": "inspect2.getclosurevars",
    "ينسبيكت_2_جيتكوراوتينيستات": "inspect2.getcoroutinestate",
    "ينسبيكت_2_جيتكوراوتينيلوكالس": "inspect2.getcoroutinelocals",
    "ينسبيكت_2_جيتكومينتس": "inspect2.getcomments",
    "ينسبيكت_2_جيتلينينو": "inspect2.getlineno",
    "ينسبيكت_2_جيتمرو": "inspect2.getmro",
    "ينسبيكت_2_جيتمودول": "inspect2.getmodule",
    "ينسبيكت_2_جيتمودولينام": "inspect2.getmodulename",
    "ينسبيكت_2_جيتميمبيرس": "inspect2.getmembers",
    "ينسبيكت_2_جيتينيرفراميس": "inspect2.getinnerframes",
    "ينسبيكت_2_ستاك": "inspect2.stack",
    "ينسبيكت_2_سيجناتور": "inspect2.Signature",
    "ينسبيكت_2_سيجناتور_2": "inspect2.signature",
    "ينسبيكت_2_سيجناتور_بيند": "inspect2.Signature.bind",
    "ينسبيكت_2_سيجناتور_بيند_بارتيال": "inspect2.Signature.bind_partial",
    "ينسبيكت_2_سيجناتور_ريبلاك": "inspect2.Signature.replace",
    "ينسبيكت_2_سيجناتور_فروم_بويلتين": "inspect2.Signature.from_builtin",
    "ينسبيكت_2_سيجناتور_فروم_فونكتيون": "inspect2.Signature.from_function",
    "ينسبيكت_2_سيجناتور_فروم_كالابل": "inspect2.Signature.from_callable",
    "ينسبيكت_2_فرام_معلومات": "inspect2.FrameInfo",
    "ينسبيكت_2_فورماتارجسبيك": "inspect2.formatargspec",
    "ينسبيكت_2_فورماتارجفالويس": "inspect2.formatargvalues",
    "ينسبيكت_2_فورماتانوتاتيون": "inspect2.formatannotation",
    "ينسبيكت_2_فورماتانوتاتيونريلاتيفيتو": "inspect2.formatannotationrelativeto",
    "ينسبيكت_2_فول_ارج_سبيك": "inspect2.FullArgSpec",
    "ينسبيكت_2_فيندساورك": "inspect2.findsource",
    "ينسبيكت_2_كلاسيفي_كلاس_اترس": "inspect2.classify_class_attrs",
    "ينسبيكت_2_كلوسور_فارس": "inspect2.ClosureVars",
    "ينسبيكت_2_كليندوك": "inspect2.cleandoc",
    "ينسبيكت_2_كورينتفرام": "inspect2.currentframe",
    "ينسبيكت_2_نهاية_من_بلوك": "inspect2.EndOfBlock",
    "ينسبيكت_2_والكتري": "inspect2.walktree",
    "ينسبيكت_2_ونوراب": "inspect2.unwrap",
    "ينسبيكت_2_يسابستراكت": "inspect2.isabstract",
    "ينسبيكت_2_يساسينكجين": "inspect2.isasyncgen",
    "ينسبيكت_2_يساسينكجينفونكتيون": "inspect2.isasyncgenfunction",
    "ينسبيكت_2_يساويتابل": "inspect2.isawaitable",
    "ينسبيكت_2_يسبويلتين": "inspect2.isbuiltin",
    "ينسبيكت_2_يستراسيباك": "inspect2.istraceback",
    "ينسبيكت_2_يسجيتسيتديسكريبتور": "inspect2.isgetsetdescriptor",
    "ينسبيكت_2_يسجينيراتور": "inspect2.isgenerator",
    "ينسبيكت_2_يسجينيراتورفونكتيون": "inspect2.isgeneratorfunction",
    "ينسبيكت_2_يسداتاديسكريبتور": "inspect2.isdatadescriptor",
    "ينسبيكت_2_يسراوتين": "inspect2.isroutine",
    "ينسبيكت_2_يسفرام": "inspect2.isframe",
    "ينسبيكت_2_يسفونكتيون": "inspect2.isfunction",
    "ينسبيكت_2_يسكلاس": "inspect2.isclass",
    "ينسبيكت_2_يسكود": "inspect2.iscode",
    "ينسبيكت_2_يسكوراوتين": "inspect2.iscoroutine",
    "ينسبيكت_2_يسكوراوتينيفونكتيون": "inspect2.iscoroutinefunction",
    "ينسبيكت_2_يسمودول": "inspect2.ismodule",
    "ينسبيكت_2_يسميثود": "inspect2.ismethod",
    "ينسبيكت_2_يسميثوديسكريبتور": "inspect2.ismethoddescriptor",
    "ينسبيكت_2_يسميمبيرديسكريبتور": "inspect2.ismemberdescriptor",
    "ينسبيكت_2_يندينتسيز": "inspect2.indentsize",
}

INSPECT2_CONSTS = {
    "ينسبيكت_2_CORO_رونينج": "inspect2.CORO_RUNNING",
    "ينسبيكت_2_CORO_سوسبينديد": "inspect2.CORO_SUSPENDED",
    "ينسبيكت_2_CORO_كريتيد": "inspect2.CORO_CREATED",
    "ينسبيكت_2_CORO_كلوسيد": "inspect2.CORO_CLOSED",
    "ينسبيكت_2_CO_ASYNC_جينيراتور": "inspect2.CO_ASYNC_GENERATOR",
    "ينسبيكت_2_CO_جينيراتور": "inspect2.CO_GENERATOR",
    "ينسبيكت_2_CO_فارارجس": "inspect2.CO_VARARGS",
    "ينسبيكت_2_CO_فاركيوردس": "inspect2.CO_VARKEYWORDS",
    "ينسبيكت_2_CO_كوراوتين": "inspect2.CO_COROUTINE",
    "ينسبيكت_2_CO_نوفري": "inspect2.CO_NOFREE",
    "ينسبيكت_2_CO_نيستيد": "inspect2.CO_NESTED",
    "ينسبيكت_2_CO_نيولوكالس": "inspect2.CO_NEWLOCALS",
    "ينسبيكت_2_CO_وبتيميزيد": "inspect2.CO_OPTIMIZED",
    "ينسبيكت_2_CO_يتيرابل_كوراوتين": "inspect2.CO_ITERABLE_COROUTINE",
    "ينسبيكت_2_GEN_رونينج": "inspect2.GEN_RUNNING",
    "ينسبيكت_2_GEN_سوسبينديد": "inspect2.GEN_SUSPENDED",
    "ينسبيكت_2_GEN_كريتيد": "inspect2.GEN_CREATED",
    "ينسبيكت_2_GEN_كلوسيد": "inspect2.GEN_CLOSED",
    "ينسبيكت_2_باراميتير_VAR_بوسيتيونال": "inspect2.Parameter.VAR_POSITIONAL",
    "ينسبيكت_2_باراميتير_VAR_كيورد": "inspect2.Parameter.VAR_KEYWORD",
    "ينسبيكت_2_باراميتير_بوسيتيونال_ONLY": "inspect2.Parameter.POSITIONAL_ONLY",
    "ينسبيكت_2_باراميتير_بوسيتيونال_OR_كيورد": "inspect2.Parameter.POSITIONAL_OR_KEYWORD",
    "ينسبيكت_2_باراميتير_كيورد_ONLY": "inspect2.Parameter.KEYWORD_ONLY",
    "ينسبيكت_2_تبفلاجس_IS_مجرد": "inspect2.TPFLAGS_IS_ABSTRACT",
}

IMPORT_MODULES = ['inspect2']
IMPORT_CHECK = r"(?<![\w.])(?:inspect2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INSPECT2_HELP = [
    "# inspect2 - مكتبة inspect2 للغة APL",
]

_INSPECT2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _inspect2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INSPECT2_CONSTS:
        return INSPECT2_CONSTS[word]
    if word in INSPECT2_FUNCS:
        return INSPECT2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INSPECT2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INSPECT2_TOKEN.sub(_inspect2_replace, text)
