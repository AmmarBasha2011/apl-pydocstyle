"""مولّد تلقائياً — مكتبة pydocstyle لـ APL.

فحص أسلوب التوثيق.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydocstyle، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDOCSTYLE_FUNCS = {
    "باي_دوك_ستايل_إعداد_تشيك_كونفيجوراتيون": "pydocstyle.config.CheckConfiguration",
    "باي_دوك_ستايل_إعداد_تشيك_ينيتياليزيد": "pydocstyle.config.check_initialized",
    "باي_دوك_ستايل_إعداد_تومل_بارسير": "pydocstyle.config.TomlParser",
    "باي_دوك_ستايل_إعداد_تومل_بارسير_اقرأ": "pydocstyle.config.TomlParser.read",
    "باي_دوك_ستايل_إعداد_تومل_بارسير_جلب": "pydocstyle.config.TomlParser.get",
    "باي_دوك_ستايل_إعداد_تومل_بارسير_جيتبولين": "pydocstyle.config.TomlParser.getboolean",
    "باي_دوك_ستايل_إعداد_تومل_بارسير_جيتينت": "pydocstyle.config.TomlParser.getint",
    "باي_دوك_ستايل_إعداد_تومل_بارسير_خيارات": "pydocstyle.config.TomlParser.options",
    "باي_دوك_ستايل_إعداد_تومل_بارسير_يملك_سيكتيون": "pydocstyle.config.TomlParser.has_section",
    "باي_دوك_ستايل_إعداد_شغّل_كونفيجوراتيون": "pydocstyle.config.RunConfiguration",
    "باي_دوك_ستايل_إعداد_كونفيجوراتيون_بارسير": "pydocstyle.config.ConfigurationParser",
    "باي_دوك_ستايل_إعداد_كونفيجوراتيون_بارسير_بارس": "pydocstyle.config.ConfigurationParser.parse",
    "باي_دوك_ستايل_إعداد_كونفيجوراتيون_بارسير_جلب_افتراضي_شغّل_كونفيجوراتيون": "pydocstyle.config.ConfigurationParser.get_default_run_configuration",
    "باي_دوك_ستايل_إعداد_كونفيجوراتيون_بارسير_جلب_فيليس_إلى_تشيك": "pydocstyle.config.ConfigurationParser.get_files_to_check",
    "باي_دوك_ستايل_إعداد_يليجال_كونفيجوراتيون": "pydocstyle.config.IllegalConfiguration",
    "باي_دوك_ستايل_بارسير_بارس_خطأ": "pydocstyle.parser.ParseError",
    "باي_دوك_ستايل_بارسير_بارسير": "pydocstyle.parser.Parser",
    "باي_دوك_ستايل_بارسير_بارسير_استهلك": "pydocstyle.parser.Parser.consume",
    "باي_دوك_ستايل_بارسير_بارسير_بارس": "pydocstyle.parser.Parser.parse",
    "باي_دوك_ستايل_بارسير_بارسير_بارس_دوكسترينج": "pydocstyle.parser.Parser.parse_docstring",
    "باي_دوك_ستايل_بارسير_بارسير_بارس_دوندير_كل": "pydocstyle.parser.Parser.parse_dunder_all",
    "باي_دوك_ستايل_بارسير_بارسير_بارس_ديفينيتيون": "pydocstyle.parser.Parser.parse_definition",
    "باي_دوك_ستايل_بارسير_بارسير_بارس_ديفينيتيونس": "pydocstyle.parser.Parser.parse_definitions",
    "باي_دوك_ستايل_بارسير_بارسير_بارس_ديكوراتورس": "pydocstyle.parser.Parser.parse_decorators",
    "باي_دوك_ستايل_بارسير_بارسير_بارس_سكيب_كومينت": "pydocstyle.parser.Parser.parse_skip_comment",
    "باي_دوك_ستايل_بارسير_بارسير_بارس_فروم_يمبورت_ستاتيمينت": "pydocstyle.parser.Parser.parse_from_import_statement",
    "باي_دوك_ستايل_بارسير_بارسير_بارس_مودول": "pydocstyle.parser.Parser.parse_module",
    "باي_دوك_ستايل_بارسير_بارسير_تشيك_كورينت": "pydocstyle.parser.Parser.check_current",
    "باي_دوك_ستايل_بارسير_بارسير_ليبفروج": "pydocstyle.parser.Parser.leapfrog",
    "باي_دوك_ستايل_بارسير_باكاج": "pydocstyle.parser.Package",
    "باي_دوك_ستايل_بارسير_توكين": "pydocstyle.parser.Token",
    "باي_دوك_ستايل_بارسير_توكين_تدفق": "pydocstyle.parser.TokenStream",
    "باي_دوك_ستايل_بارسير_توكين_تدفق_موف": "pydocstyle.parser.TokenStream.move",
    "باي_دوك_ستايل_بارسير_توكين_كيند": "pydocstyle.parser.TokenKind",
    "باي_دوك_ستايل_بارسير_دوكسترينج": "pydocstyle.parser.Docstring",
    "باي_دوك_ستايل_بارسير_ديفينيتيون": "pydocstyle.parser.Definition",
    "باي_دوك_ستايل_بارسير_فونكتيون": "pydocstyle.parser.Function",
    "باي_دوك_ستايل_بارسير_فونكتيون_يس_بروبيرتي": "pydocstyle.parser.Function.is_property",
    "باي_دوك_ستايل_بارسير_قيمة": "pydocstyle.parser.Value",
    "باي_دوك_ستايل_بارسير_كل_خطأ": "pydocstyle.parser.AllError",
    "باي_دوك_ستايل_بارسير_كلاس": "pydocstyle.parser.Class",
    "باي_دوك_ستايل_بارسير_مزخرف": "pydocstyle.parser.Decorator",
    "باي_دوك_ستايل_بارسير_مودول": "pydocstyle.parser.Module",
    "باي_دوك_ستايل_بارسير_ميثود": "pydocstyle.parser.Method",
    "باي_دوك_ستايل_بارسير_نيستيد_فونكتيون": "pydocstyle.parser.NestedFunction",
    "باي_دوك_ستايل_بارسير_نيستيد_كلاس": "pydocstyle.parser.NestedClass",
    "باي_دوك_ستايل_بارسير_هومانيز": "pydocstyle.parser.humanize",
    "باي_دوك_ستايل_بارسير_ونيكسبيكتيد_توكين_خطأ": "pydocstyle.parser.UnexpectedTokenError",
    "باي_دوك_ستايل_تشيكير_تشيك": "pydocstyle.checker.check",
    "باي_دوك_ستايل_تشيكير_تشيك_فور": "pydocstyle.checker.check_for",
    "باي_دوك_ستايل_تشيكير_جلب_فونكتيون_ارجس": "pydocstyle.checker.get_function_args",
    "باي_دوك_ستايل_تشيكير_جلب_ليدينج_كلمات": "pydocstyle.checker.get_leading_words",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير": "pydocstyle.checker.ConventionChecker",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_باكسلاشيس": "pydocstyle.checker.ConventionChecker.check_backslashes",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_بلانك_بعد_سوماري": "pydocstyle.checker.ConventionChecker.check_blank_after_summary",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_بلانك_قبل_بعد_كلاس": "pydocstyle.checker.ConventionChecker.check_blank_before_after_class",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_تريبل_داوبل_كوتيس": "pydocstyle.checker.ConventionChecker.check_triple_double_quotes",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_دوكسترينج_سيكتيونس": "pydocstyle.checker.ConventionChecker.check_docstring_sections",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_دوكسترينج_ميسينج": "pydocstyle.checker.ConventionChecker.check_docstring_missing",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_دوكسترينج_يمبتي": "pydocstyle.checker.ConventionChecker.check_docstring_empty",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_ساورك": "pydocstyle.checker.ConventionChecker.check_source",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_ستارتس_ويث_ثيس": "pydocstyle.checker.ConventionChecker.check_starts_with_this",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_سوراوندينج_وهيتيسباسيس": "pydocstyle.checker.ConventionChecker.check_surrounding_whitespaces",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_كابيتاليزيد": "pydocstyle.checker.ConventionChecker.check_capitalized",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_مولتي_سطر_سوماري_بدء": "pydocstyle.checker.ConventionChecker.check_multi_line_summary_start",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_نهاية_ويث_بونكتواتيون": "pydocstyle.checker.ConventionChecker.check_ends_with_punctuation",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_نهاية_ويث_بيريود": "pydocstyle.checker.ConventionChecker.check_ends_with_period",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_نو_بلانك_قبل": "pydocstyle.checker.ConventionChecker.check_no_blank_before",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_نو_سيجناتور": "pydocstyle.checker.ConventionChecker.check_no_signature",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_نيولين_بعد_آخر_باراجراف": "pydocstyle.checker.ConventionChecker.check_newline_after_last_paragraph",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_واحد_لينيرس": "pydocstyle.checker.ConventionChecker.check_one_liners",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_يف_نيديد": "pydocstyle.checker.ConventionChecker.check_if_needed",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_يمبيراتيف_مود": "pydocstyle.checker.ConventionChecker.check_imperative_mood",
    "باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_يندينت": "pydocstyle.checker.ConventionChecker.check_indent",
    "باي_دوك_ستايل_تشيكير_ليدينج_سباك": "pydocstyle.checker.leading_space",
    "باي_دوك_ستايل_تشيكير_يس_اسي": "pydocstyle.checker.is_ascii",
    "باي_دوك_ستايل_تشيكير_يس_ديف_ارج_بريفات": "pydocstyle.checker.is_def_arg_private",
    "باي_دوك_ستايل_فيولاتيونس_اتر_قاموس": "pydocstyle.violations.AttrDict",
    "باي_دوك_ستايل_فيولاتيونس_خطأ": "pydocstyle.violations.Error",
    "باي_دوك_ستايل_فيولاتيونس_خطأ_بارامس": "pydocstyle.violations.ErrorParams",
    "باي_دوك_ستايل_فيولاتيونس_خطأ_ريجيستري": "pydocstyle.violations.ErrorRegistry",
    "باي_دوك_ستايل_فيولاتيونس_خطأ_ريجيستري_إلى_رست": "pydocstyle.violations.ErrorRegistry.to_rst",
    "باي_دوك_ستايل_فيولاتيونس_خطأ_ريجيستري_إنشاء_جمّع": "pydocstyle.violations.ErrorRegistry.create_group",
    "باي_دوك_ستايل_فيولاتيونس_خطأ_ريجيستري_جلب_خطأ_كوديس": "pydocstyle.violations.ErrorRegistry.get_error_codes",
    "باي_دوك_ستايل_فيولاتيونس_خطأ_ضبط_كونتيكست": "pydocstyle.violations.Error.set_context",
    "باي_دوك_ستايل_كلي_ريتورن_كود": "pydocstyle.cli.ReturnCode",
    "باي_دوك_ستايل_كلي_سيتوب_تدفق_هاندليرس": "pydocstyle.cli.setup_stream_handlers",
    "باي_دوك_ستايل_كلي_شغّل_بيدوكستيل": "pydocstyle.cli.run_pydocstyle",
    "باي_دوك_ستايل_كلي_مين": "pydocstyle.cli.main",
    "باي_دوك_ستايل_وتيلس_بيرويس": "pydocstyle.utils.pairwise",
    "باي_دوك_ستايل_وتيلس_ستريب_نون_الفانوميريك": "pydocstyle.utils.strip_non_alphanumeric",
    "باي_دوك_ستايل_وتيلس_كومون_بريفيكس_طول": "pydocstyle.utils.common_prefix_length",
    "باي_دوك_ستايل_وتيلس_يس_بلانك": "pydocstyle.utils.is_blank",
    "باي_دوك_ستايل_وردليستس_حمّل_وردليست": "pydocstyle.wordlists.load_wordlist",
    "باي_دوك_ستايل_وردليستس_ماك_يمبيراتيف_فيربس_قاموس": "pydocstyle.wordlists.make_imperative_verbs_dict",
}

PYDOCSTYLE_CONSTS = {
    "باي_دوك_ستايل_إعداد_كونفيجوراتيون_بارسير_افتراضي_MATCH_DIR_RE": "pydocstyle.config.ConfigurationParser.DEFAULT_MATCH_DIR_RE",
    "باي_دوك_ستايل_إعداد_كونفيجوراتيون_بارسير_افتراضي_MATCH_RE": "pydocstyle.config.ConfigurationParser.DEFAULT_MATCH_RE",
    "باي_دوك_ستايل_إعداد_كونفيجوراتيون_بارسير_افتراضي_بروبيرتي_ديكوراتورس": "pydocstyle.config.ConfigurationParser.DEFAULT_PROPERTY_DECORATORS",
    "باي_دوك_ستايل_إعداد_كونفيجوراتيون_بارسير_افتراضي_يجنور_SELF_ONLY_INIT": "pydocstyle.config.ConfigurationParser.DEFAULT_IGNORE_SELF_ONLY_INIT",
    "باي_دوك_ستايل_إعداد_كونفيجوراتيون_بارسير_افتراضي_يجنور_ديكوراتورس_RE": "pydocstyle.config.ConfigurationParser.DEFAULT_IGNORE_DECORATORS_RE",
}

IMPORT_MODULES = ['pydocstyle', 'pydocstyle.checker', 'pydocstyle.cli', 'pydocstyle.config', 'pydocstyle.parser', 'pydocstyle.utils', 'pydocstyle.violations', 'pydocstyle.wordlists']
IMPORT_CHECK = r"(?<![\w.])(?:pydocstyle)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDOCSTYLE_HELP = [
    "# pydocstyle - فحص أسلوب التوثيق",
]

_PYDOCSTYLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydocstyle_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDOCSTYLE_CONSTS:
        return PYDOCSTYLE_CONSTS[word]
    if word in PYDOCSTYLE_FUNCS:
        return PYDOCSTYLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDOCSTYLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDOCSTYLE_TOKEN.sub(_pydocstyle_replace, text)
