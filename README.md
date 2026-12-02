# مكتبة pydocstyle للغة APL

فحص أسلوب التوثيق. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pydocstyle`.

## التثبيت

```
عمار مكتبة تحميل pydocstyle
```

أو من داخل مشروعك:

```apl
استورد pydocstyle
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pydocstyle`، فلازم تكون متسطبة:

```
pip install pydocstyle
```

## الكلمات اللي بتضيفها

**100 عنصراً عربياً** (الدوال: 95، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باي_دوك_ستايل_إعداد_تشيك_كونفيجوراتيون` | `pydocstyle.config.CheckConfiguration` | دالة |
| `باي_دوك_ستايل_إعداد_تشيك_ينيتياليزيد` | `pydocstyle.config.check_initialized` | دالة |
| `باي_دوك_ستايل_إعداد_تومل_بارسير` | `pydocstyle.config.TomlParser` | دالة |
| `باي_دوك_ستايل_إعداد_تومل_بارسير_اقرأ` | `pydocstyle.config.TomlParser.read` | دالة |
| `باي_دوك_ستايل_إعداد_تومل_بارسير_جلب` | `pydocstyle.config.TomlParser.get` | دالة |
| `باي_دوك_ستايل_إعداد_تومل_بارسير_جيتبولين` | `pydocstyle.config.TomlParser.getboolean` | دالة |
| `باي_دوك_ستايل_إعداد_تومل_بارسير_جيتينت` | `pydocstyle.config.TomlParser.getint` | دالة |
| `باي_دوك_ستايل_إعداد_تومل_بارسير_خيارات` | `pydocstyle.config.TomlParser.options` | دالة |
| `باي_دوك_ستايل_إعداد_تومل_بارسير_يملك_سيكتيون` | `pydocstyle.config.TomlParser.has_section` | دالة |
| `باي_دوك_ستايل_إعداد_شغّل_كونفيجوراتيون` | `pydocstyle.config.RunConfiguration` | دالة |
| `باي_دوك_ستايل_إعداد_كونفيجوراتيون_بارسير` | `pydocstyle.config.ConfigurationParser` | دالة |
| `باي_دوك_ستايل_إعداد_كونفيجوراتيون_بارسير_بارس` | `pydocstyle.config.ConfigurationParser.parse` | دالة |
| `باي_دوك_ستايل_إعداد_كونفيجوراتيون_بارسير_جلب_افتراضي_شغّل_كونفيجوراتيون` | `pydocstyle.config.ConfigurationParser.get_default_run_configuration` | دالة |
| `باي_دوك_ستايل_إعداد_كونفيجوراتيون_بارسير_جلب_فيليس_إلى_تشيك` | `pydocstyle.config.ConfigurationParser.get_files_to_check` | دالة |
| `باي_دوك_ستايل_إعداد_يليجال_كونفيجوراتيون` | `pydocstyle.config.IllegalConfiguration` | دالة |
| `باي_دوك_ستايل_بارسير_بارس_خطأ` | `pydocstyle.parser.ParseError` | دالة |
| `باي_دوك_ستايل_بارسير_بارسير` | `pydocstyle.parser.Parser` | دالة |
| `باي_دوك_ستايل_بارسير_بارسير_استهلك` | `pydocstyle.parser.Parser.consume` | دالة |
| `باي_دوك_ستايل_بارسير_بارسير_بارس` | `pydocstyle.parser.Parser.parse` | دالة |
| `باي_دوك_ستايل_بارسير_بارسير_بارس_دوكسترينج` | `pydocstyle.parser.Parser.parse_docstring` | دالة |
| `باي_دوك_ستايل_بارسير_بارسير_بارس_دوندير_كل` | `pydocstyle.parser.Parser.parse_dunder_all` | دالة |
| `باي_دوك_ستايل_بارسير_بارسير_بارس_ديفينيتيون` | `pydocstyle.parser.Parser.parse_definition` | دالة |
| `باي_دوك_ستايل_بارسير_بارسير_بارس_ديفينيتيونس` | `pydocstyle.parser.Parser.parse_definitions` | دالة |
| `باي_دوك_ستايل_بارسير_بارسير_بارس_ديكوراتورس` | `pydocstyle.parser.Parser.parse_decorators` | دالة |
| `باي_دوك_ستايل_بارسير_بارسير_بارس_سكيب_كومينت` | `pydocstyle.parser.Parser.parse_skip_comment` | دالة |
| `باي_دوك_ستايل_بارسير_بارسير_بارس_فروم_يمبورت_ستاتيمينت` | `pydocstyle.parser.Parser.parse_from_import_statement` | دالة |
| `باي_دوك_ستايل_بارسير_بارسير_بارس_مودول` | `pydocstyle.parser.Parser.parse_module` | دالة |
| `باي_دوك_ستايل_بارسير_بارسير_تشيك_كورينت` | `pydocstyle.parser.Parser.check_current` | دالة |
| `باي_دوك_ستايل_بارسير_بارسير_ليبفروج` | `pydocstyle.parser.Parser.leapfrog` | دالة |
| `باي_دوك_ستايل_بارسير_باكاج` | `pydocstyle.parser.Package` | دالة |
| `باي_دوك_ستايل_بارسير_توكين` | `pydocstyle.parser.Token` | دالة |
| `باي_دوك_ستايل_بارسير_توكين_تدفق` | `pydocstyle.parser.TokenStream` | دالة |
| `باي_دوك_ستايل_بارسير_توكين_تدفق_موف` | `pydocstyle.parser.TokenStream.move` | دالة |
| `باي_دوك_ستايل_بارسير_توكين_كيند` | `pydocstyle.parser.TokenKind` | دالة |
| `باي_دوك_ستايل_بارسير_دوكسترينج` | `pydocstyle.parser.Docstring` | دالة |
| `باي_دوك_ستايل_بارسير_ديفينيتيون` | `pydocstyle.parser.Definition` | دالة |
| `باي_دوك_ستايل_بارسير_فونكتيون` | `pydocstyle.parser.Function` | دالة |
| `باي_دوك_ستايل_بارسير_فونكتيون_يس_بروبيرتي` | `pydocstyle.parser.Function.is_property` | دالة |
| `باي_دوك_ستايل_بارسير_قيمة` | `pydocstyle.parser.Value` | دالة |
| `باي_دوك_ستايل_بارسير_كل_خطأ` | `pydocstyle.parser.AllError` | دالة |
| `باي_دوك_ستايل_بارسير_كلاس` | `pydocstyle.parser.Class` | دالة |
| `باي_دوك_ستايل_بارسير_مزخرف` | `pydocstyle.parser.Decorator` | دالة |
| `باي_دوك_ستايل_بارسير_مودول` | `pydocstyle.parser.Module` | دالة |
| `باي_دوك_ستايل_بارسير_ميثود` | `pydocstyle.parser.Method` | دالة |
| `باي_دوك_ستايل_بارسير_نيستيد_فونكتيون` | `pydocstyle.parser.NestedFunction` | دالة |
| `باي_دوك_ستايل_بارسير_نيستيد_كلاس` | `pydocstyle.parser.NestedClass` | دالة |
| `باي_دوك_ستايل_بارسير_هومانيز` | `pydocstyle.parser.humanize` | دالة |
| `باي_دوك_ستايل_بارسير_ونيكسبيكتيد_توكين_خطأ` | `pydocstyle.parser.UnexpectedTokenError` | دالة |
| `باي_دوك_ستايل_تشيكير_تشيك` | `pydocstyle.checker.check` | دالة |
| `باي_دوك_ستايل_تشيكير_تشيك_فور` | `pydocstyle.checker.check_for` | دالة |
| `باي_دوك_ستايل_تشيكير_جلب_فونكتيون_ارجس` | `pydocstyle.checker.get_function_args` | دالة |
| `باي_دوك_ستايل_تشيكير_جلب_ليدينج_كلمات` | `pydocstyle.checker.get_leading_words` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير` | `pydocstyle.checker.ConventionChecker` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_باكسلاشيس` | `pydocstyle.checker.ConventionChecker.check_backslashes` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_بلانك_بعد_سوماري` | `pydocstyle.checker.ConventionChecker.check_blank_after_summary` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_بلانك_قبل_بعد_كلاس` | `pydocstyle.checker.ConventionChecker.check_blank_before_after_class` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_تريبل_داوبل_كوتيس` | `pydocstyle.checker.ConventionChecker.check_triple_double_quotes` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_دوكسترينج_سيكتيونس` | `pydocstyle.checker.ConventionChecker.check_docstring_sections` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_دوكسترينج_ميسينج` | `pydocstyle.checker.ConventionChecker.check_docstring_missing` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_دوكسترينج_يمبتي` | `pydocstyle.checker.ConventionChecker.check_docstring_empty` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_ساورك` | `pydocstyle.checker.ConventionChecker.check_source` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_ستارتس_ويث_ثيس` | `pydocstyle.checker.ConventionChecker.check_starts_with_this` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_سوراوندينج_وهيتيسباسيس` | `pydocstyle.checker.ConventionChecker.check_surrounding_whitespaces` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_كابيتاليزيد` | `pydocstyle.checker.ConventionChecker.check_capitalized` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_مولتي_سطر_سوماري_بدء` | `pydocstyle.checker.ConventionChecker.check_multi_line_summary_start` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_نهاية_ويث_بونكتواتيون` | `pydocstyle.checker.ConventionChecker.check_ends_with_punctuation` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_نهاية_ويث_بيريود` | `pydocstyle.checker.ConventionChecker.check_ends_with_period` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_نو_بلانك_قبل` | `pydocstyle.checker.ConventionChecker.check_no_blank_before` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_نو_سيجناتور` | `pydocstyle.checker.ConventionChecker.check_no_signature` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_نيولين_بعد_آخر_باراجراف` | `pydocstyle.checker.ConventionChecker.check_newline_after_last_paragraph` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_واحد_لينيرس` | `pydocstyle.checker.ConventionChecker.check_one_liners` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_يف_نيديد` | `pydocstyle.checker.ConventionChecker.check_if_needed` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_يمبيراتيف_مود` | `pydocstyle.checker.ConventionChecker.check_imperative_mood` | دالة |
| `باي_دوك_ستايل_تشيكير_كونفينتيون_تشيكير_تشيك_يندينت` | `pydocstyle.checker.ConventionChecker.check_indent` | دالة |
| `باي_دوك_ستايل_تشيكير_ليدينج_سباك` | `pydocstyle.checker.leading_space` | دالة |
| `باي_دوك_ستايل_تشيكير_يس_اسي` | `pydocstyle.checker.is_ascii` | دالة |
| `باي_دوك_ستايل_تشيكير_يس_ديف_ارج_بريفات` | `pydocstyle.checker.is_def_arg_private` | دالة |
| `باي_دوك_ستايل_فيولاتيونس_اتر_قاموس` | `pydocstyle.violations.AttrDict` | دالة |
| `باي_دوك_ستايل_فيولاتيونس_خطأ` | `pydocstyle.violations.Error` | دالة |
| `باي_دوك_ستايل_فيولاتيونس_خطأ_بارامس` | `pydocstyle.violations.ErrorParams` | دالة |
| `باي_دوك_ستايل_فيولاتيونس_خطأ_ريجيستري` | `pydocstyle.violations.ErrorRegistry` | دالة |
| `باي_دوك_ستايل_فيولاتيونس_خطأ_ريجيستري_إلى_رست` | `pydocstyle.violations.ErrorRegistry.to_rst` | دالة |
| `باي_دوك_ستايل_فيولاتيونس_خطأ_ريجيستري_إنشاء_جمّع` | `pydocstyle.violations.ErrorRegistry.create_group` | دالة |
| `باي_دوك_ستايل_فيولاتيونس_خطأ_ريجيستري_جلب_خطأ_كوديس` | `pydocstyle.violations.ErrorRegistry.get_error_codes` | دالة |
| `باي_دوك_ستايل_فيولاتيونس_خطأ_ضبط_كونتيكست` | `pydocstyle.violations.Error.set_context` | دالة |
| `باي_دوك_ستايل_كلي_ريتورن_كود` | `pydocstyle.cli.ReturnCode` | دالة |
| `باي_دوك_ستايل_كلي_سيتوب_تدفق_هاندليرس` | `pydocstyle.cli.setup_stream_handlers` | دالة |
| `باي_دوك_ستايل_كلي_شغّل_بيدوكستيل` | `pydocstyle.cli.run_pydocstyle` | دالة |
| `باي_دوك_ستايل_كلي_مين` | `pydocstyle.cli.main` | دالة |
| `باي_دوك_ستايل_وتيلس_بيرويس` | `pydocstyle.utils.pairwise` | دالة |
| `باي_دوك_ستايل_وتيلس_ستريب_نون_الفانوميريك` | `pydocstyle.utils.strip_non_alphanumeric` | دالة |
| `باي_دوك_ستايل_وتيلس_كومون_بريفيكس_طول` | `pydocstyle.utils.common_prefix_length` | دالة |
| `باي_دوك_ستايل_وتيلس_يس_بلانك` | `pydocstyle.utils.is_blank` | دالة |
| `باي_دوك_ستايل_وردليستس_حمّل_وردليست` | `pydocstyle.wordlists.load_wordlist` | دالة |
| `باي_دوك_ستايل_وردليستس_ماك_يمبيراتيف_فيربس_قاموس` | `pydocstyle.wordlists.make_imperative_verbs_dict` | دالة |
| `باي_دوك_ستايل_إعداد_كونفيجوراتيون_بارسير_افتراضي_MATCH_DIR_RE` | `pydocstyle.config.ConfigurationParser.DEFAULT_MATCH_DIR_RE` | ثابت |
| `باي_دوك_ستايل_إعداد_كونفيجوراتيون_بارسير_افتراضي_MATCH_RE` | `pydocstyle.config.ConfigurationParser.DEFAULT_MATCH_RE` | ثابت |
| `باي_دوك_ستايل_إعداد_كونفيجوراتيون_بارسير_افتراضي_بروبيرتي_ديكوراتورس` | `pydocstyle.config.ConfigurationParser.DEFAULT_PROPERTY_DECORATORS` | ثابت |
| `باي_دوك_ستايل_إعداد_كونفيجوراتيون_بارسير_افتراضي_يجنور_SELF_ONLY_INIT` | `pydocstyle.config.ConfigurationParser.DEFAULT_IGNORE_SELF_ONLY_INIT` | ثابت |
| `باي_دوك_ستايل_إعداد_كونفيجوراتيون_بارسير_افتراضي_يجنور_ديكوراتورس_RE` | `pydocstyle.config.ConfigurationParser.DEFAULT_IGNORE_DECORATORS_RE` | ثابت |
