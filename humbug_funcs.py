"""مولّد تلقائياً — مكتبة humbug لـ APL.

مكتبة humbug للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية humbug، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HUMBUG_FUNCS = {
    "هومبوج_بلاكليست_جينيرات_صفّي_باراميتيرس_حسب_مفتاح_فن": "humbug.blacklist.generate_filter_parameters_by_key_fn",
    "هومبوج_بلاكليست_جينيرات_صفّي_باراميتيرس_حسب_مفتاح_ينير_فن": "humbug.blacklist.generate_filter_parameters_by_key_inner_fn",
    "هومبوج_تيست_بلاكليست_تيست_جينيرات_صفّي_باراميتيرس_حسب_مفتاح_فونكتيون": "humbug.test_blacklist.TestGenerateFilterParametersByKeyFunction",
    "هومبوج_تيست_بلاكليست_تيست_جينيرات_صفّي_باراميتيرس_حسب_مفتاح_فونكتيون_تيست_كاس_ينسينسيتيف_مطابقات": "humbug.test_blacklist.TestGenerateFilterParametersByKeyFunction.test_case_insensitive_matches",
    "هومبوج_تيست_بلاكليست_تيست_جينيرات_صفّي_باراميتيرس_حسب_مفتاح_فونكتيون_تيست_يكساكت_مطابقات": "humbug.test_blacklist.TestGenerateFilterParametersByKeyFunction.test_exact_matches",
    "هومبوج_تيست_ريبورت_تيست_ريبورتير": "humbug.test_report.TestReporter",
    "هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_باكاجيس_ريبورت_سوكسيسفول": "humbug.test_report.TestReporter.test_packages_report_successful",
    "هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_بوست_بودي": "humbug.test_report.TestReporter.test_post_body",
    "هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_خطأ_ريبورت_سوكسيسفول": "humbug.test_report.TestReporter.test_error_report_successful",
    "هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_ريكورد_استدعاء": "humbug.test_report.TestReporter.test_record_call",
    "هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_ريكورد_يرورس": "humbug.test_report.TestReporter.test_record_errors",
    "هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_سيستيم_ريبورت_سوكسيسفول": "humbug.test_report.TestReporter.test_system_report_successful",
    "هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_فيتور_ريبورت": "humbug.test_report.TestReporter.test_feature_report",
    "هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_فيتور_ريبورت_نوت_ابلي_بلاكليست": "humbug.test_report.TestReporter.test_feature_report_not_apply_blacklist",
    "هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_كوستوم_ريبورت_سوكسيسفول": "humbug.test_report.TestReporter.test_custom_report_successful",
    "هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_كومباوند_ريبورت_سوكسيسفول": "humbug.test_report.TestReporter.test_compound_report_successful",
    "هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_ميتريكس_ريبورت": "humbug.test_report.TestReporter.test_metrics_report",
    "هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_ينف_ريبورت_سوكسيسفول": "humbug.test_report.TestReporter.test_env_report_successful",
    "هومبوج_تيست_ريبورت_تيست_ريبورتير_ضبط_وب": "humbug.test_report.TestReporter.setUp",
    "هومبوج_تيست_سيستيم_ينفورماتيون_تيست_جينيرات_سيستيم_ينفورماتيون": "humbug.test_system_information.TestGenerateSystemInformation",
    "هومبوج_تيست_سيستيم_ينفورماتيون_تيست_جينيرات_سيستيم_ينفورماتيون_تيست_جينيرات_سيستيم_ينفورماتيون": "humbug.test_system_information.TestGenerateSystemInformation.test_generate_system_information",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت": "humbug.test_consent.TestHumbugConsent",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تير_دون": "humbug.test_consent.TestHumbugConsent.tearDown",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_أساس_كونسينت_افيرماتيف": "humbug.test_consent.TestHumbugConsent.test_base_consent_affirmative",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_أساس_كونسينت_نيجاتيف": "humbug.test_consent.TestHumbugConsent.test_base_consent_negative",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_برومبت_وسير_اكسيبت": "humbug.test_consent.TestHumbugConsent.test_prompt_user_accept",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_برومبت_وسير_ريجيكت": "humbug.test_consent.TestHumbugConsent.test_prompt_user_reject",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_برومبت_وسير_ينفاليد_ريسبونسيس": "humbug.test_consent.TestHumbugConsent.test_prompt_user_invalid_responses",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_بوجير_عند": "humbug.test_consent.TestHumbugConsent.test_bugger_on",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_بوجير_وف": "humbug.test_consent.TestHumbugConsent.test_bugger_off",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_ديناميك_كونسينت_كل_الو": "humbug.test_consent.TestHumbugConsent.test_dynamic_consent_all_allow",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_ديناميك_كونسينت_ميدل_ريجيكت_وبت_اوت_فار": "humbug.test_consent.TestHumbugConsent.test_dynamic_consent_middle_reject_opt_out_var",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_ديناميك_كونسينت_ميدل_ريجيكت_وبت_ين_فار": "humbug.test_consent.TestHumbugConsent.test_dynamic_consent_middle_reject_opt_in_var",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_ديناميك_كونسينت_ينفار_وبت_اوت_افيرماتيف": "humbug.test_consent.TestHumbugConsent.test_dynamic_consent_envvar_opt_out_affirmative",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_ديناميك_كونسينت_ينفار_وبت_اوت_نوت_ضبط": "humbug.test_consent.TestHumbugConsent.test_dynamic_consent_envvar_opt_out_not_set",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_ديناميك_كونسينت_ينفار_وبت_اوت_نيجاتيف": "humbug.test_consent.TestHumbugConsent.test_dynamic_consent_envvar_opt_out_negative",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_ديناميك_كونسينت_ينفار_وبت_ين_افيرماتيف": "humbug.test_consent.TestHumbugConsent.test_dynamic_consent_envvar_opt_in_affirmative",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_ديناميك_كونسينت_ينفار_وبت_ين_نوت_ضبط": "humbug.test_consent.TestHumbugConsent.test_dynamic_consent_envvar_opt_in_not_set",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_ديناميك_كونسينت_ينفار_وبت_ين_نيجاتيف": "humbug.test_consent.TestHumbugConsent.test_dynamic_consent_envvar_opt_in_negative",
    "هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_ضبط_وب": "humbug.test_consent.TestHumbugConsent.setUp",
    "هومبوج_ريبورت_بوجاوت_ونيكسبيكتيد_ستاتوس_ريسبونس": "humbug.report.BugoutUnexpectedStatusResponse",
    "هومبوج_ريبورت_ريبورت": "humbug.report.Report",
    "هومبوج_ريبورت_ريبورتير": "humbug.report.Reporter",
    "هومبوج_ريبورت_ريبورتير_بوبليش": "humbug.report.Reporter.publish",
    "هومبوج_ريبورت_موديس": "humbug.report.Modes",
    "هومبوج_ريبورت_هومبوج_ريبورتير": "humbug.report.HumbugReporter",
    "هومبوج_ريبورت_هومبوج_ريبورتير_انتظار": "humbug.report.HumbugReporter.wait",
    "هومبوج_ريبورت_هومبوج_ريبورتير_باكاجيس_ريبورت": "humbug.report.HumbugReporter.packages_report",
    "هومبوج_ريبورت_هومبوج_ريبورتير_بوبليش": "humbug.report.HumbugReporter.publish",
    "هومبوج_ريبورت_هومبوج_ريبورتير_تسجيل_ريبورت": "humbug.report.HumbugReporter.logging_report",
    "هومبوج_ريبورت_هومبوج_ريبورتير_خطأ_ريبورت": "humbug.report.HumbugReporter.error_report",
    "هومبوج_ريبورت_هومبوج_ريبورتير_ريكورد_استدعاء": "humbug.report.HumbugReporter.record_call",
    "هومبوج_ريبورت_هومبوج_ريبورتير_ريكورد_يرورس": "humbug.report.HumbugReporter.record_errors",
    "هومبوج_ريبورت_هومبوج_ريبورتير_سيتوب_لوجيرهوك": "humbug.report.HumbugReporter.setup_loggerhook",
    "هومبوج_ريبورت_هومبوج_ريبورتير_سيتوب_نوتيبوك_يكسيبثوك": "humbug.report.HumbugReporter.setup_notebook_excepthook",
    "هومبوج_ريبورت_هومبوج_ريبورتير_سيتوب_يكسيبثوك": "humbug.report.HumbugReporter.setup_excepthook",
    "هومبوج_ريبورت_هومبوج_ريبورتير_سيستيم_تاجس": "humbug.report.HumbugReporter.system_tags",
    "هومبوج_ريبورت_هومبوج_ريبورتير_سيستيم_ريبورت": "humbug.report.HumbugReporter.system_report",
    "هومبوج_ريبورت_هومبوج_ريبورتير_فيتور_ريبورت": "humbug.report.HumbugReporter.feature_report",
    "هومبوج_ريبورت_هومبوج_ريبورتير_كوستوم_ريبورت": "humbug.report.HumbugReporter.custom_report",
    "هومبوج_ريبورت_هومبوج_ريبورتير_كومباوند_ريبورت": "humbug.report.HumbugReporter.compound_report",
    "هومبوج_ريبورت_هومبوج_ريبورتير_ميتريكس_ريبورت": "humbug.report.HumbugReporter.metrics_report",
    "هومبوج_ريبورت_هومبوج_ريبورتير_ينف_ريبورت": "humbug.report.HumbugReporter.env_report",
    "هومبوج_سيستيم_ينفورماتيون_جينيرات": "humbug.system_information.generate",
    "هومبوج_سيستيم_ينفورماتيون_سيستيم_ينفورماتيون": "humbug.system_information.SystemInformation",
    "هومبوج_كونسينت_برومبت_وسير": "humbug.consent.prompt_user",
    "هومبوج_كونسينت_هومبوج_كونسينت": "humbug.consent.HumbugConsent",
    "هومبوج_كونسينت_هومبوج_كونسينت_تشيك": "humbug.consent.HumbugConsent.check",
    "هومبوج_كونسينت_ينفيرونمينت_فاريابل_وبت_اوت": "humbug.consent.environment_variable_opt_out",
    "هومبوج_كونسينت_ينفيرونمينت_فاريابل_وبت_ين": "humbug.consent.environment_variable_opt_in",
    "هومبوج_وتيلس_جلب_افتح_فيليس_ميتريكس": "humbug.utils.get_open_files_metrics",
    "هومبوج_وتيلس_جلب_بروسيسيس_ميتريكس": "humbug.utils.get_processes_metrics",
    "هومبوج_وتيلس_جلب_ثريد_ميتريكس": "humbug.utils.get_thread_metrics",
    "هومبوج_وتيلس_جلب_جبو_ميتريكس": "humbug.utils.get_gpu_metrics",
    "هومبوج_وتيلس_جلب_ديسك_ميتريكس": "humbug.utils.get_disk_metrics",
    "هومبوج_وتيلس_جلب_كبو_ميتريكس": "humbug.utils.get_cpu_metrics",
    "هومبوج_وتيلس_جلب_ميموري_ميتريكس": "humbug.utils.get_memory_metrics",
    "هومبوج_وتيلس_جلب_نيتورك_ميتريكس": "humbug.utils.get_network_metrics",
}

HUMBUG_CONSTS = {
    "هومبوج_ريبورت_افتراضي_URL": "humbug.report.DEFAULT_URL",
    "هومبوج_كونسينت_هومبوج_كونسينت_بوجير_OFF": "humbug.consent.HumbugConsent.BUGGER_OFF",
}

IMPORT_MODULES = ['humbug', 'humbug.blacklist', 'humbug.consent', 'humbug.report', 'humbug.system_information', 'humbug.test_blacklist', 'humbug.test_consent', 'humbug.test_report', 'humbug.test_system_information', 'humbug.utils']
IMPORT_CHECK = r"(?<![\w.])(?:humbug)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HUMBUG_HELP = [
    "# humbug - مكتبة humbug للغة APL",
]

_HUMBUG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _humbug_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HUMBUG_CONSTS:
        return HUMBUG_CONSTS[word]
    if word in HUMBUG_FUNCS:
        return HUMBUG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HUMBUG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HUMBUG_TOKEN.sub(_humbug_replace, text)
