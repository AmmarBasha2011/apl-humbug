# مكتبة humbug للغة APL

مكتبة humbug للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `humbug`.

## التثبيت

```
عمار مكتبة تحميل humbug
```

أو من داخل مشروعك:

```apl
استورد humbug
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `humbug`، فلازم تكون متسطبة:

```
pip install humbug
```

## الكلمات اللي بتضيفها

**80 عنصراً عربياً** (الدوال: 78، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هومبوج_بلاكليست_جينيرات_صفّي_باراميتيرس_حسب_مفتاح_فن` | `humbug.blacklist.generate_filter_parameters_by_key_fn` | دالة |
| `هومبوج_بلاكليست_جينيرات_صفّي_باراميتيرس_حسب_مفتاح_ينير_فن` | `humbug.blacklist.generate_filter_parameters_by_key_inner_fn` | دالة |
| `هومبوج_تيست_بلاكليست_تيست_جينيرات_صفّي_باراميتيرس_حسب_مفتاح_فونكتيون` | `humbug.test_blacklist.TestGenerateFilterParametersByKeyFunction` | دالة |
| `هومبوج_تيست_بلاكليست_تيست_جينيرات_صفّي_باراميتيرس_حسب_مفتاح_فونكتيون_تيست_كاس_ينسينسيتيف_مطابقات` | `humbug.test_blacklist.TestGenerateFilterParametersByKeyFunction.test_case_insensitive_matches` | دالة |
| `هومبوج_تيست_بلاكليست_تيست_جينيرات_صفّي_باراميتيرس_حسب_مفتاح_فونكتيون_تيست_يكساكت_مطابقات` | `humbug.test_blacklist.TestGenerateFilterParametersByKeyFunction.test_exact_matches` | دالة |
| `هومبوج_تيست_ريبورت_تيست_ريبورتير` | `humbug.test_report.TestReporter` | دالة |
| `هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_باكاجيس_ريبورت_سوكسيسفول` | `humbug.test_report.TestReporter.test_packages_report_successful` | دالة |
| `هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_بوست_بودي` | `humbug.test_report.TestReporter.test_post_body` | دالة |
| `هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_خطأ_ريبورت_سوكسيسفول` | `humbug.test_report.TestReporter.test_error_report_successful` | دالة |
| `هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_ريكورد_استدعاء` | `humbug.test_report.TestReporter.test_record_call` | دالة |
| `هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_ريكورد_يرورس` | `humbug.test_report.TestReporter.test_record_errors` | دالة |
| `هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_سيستيم_ريبورت_سوكسيسفول` | `humbug.test_report.TestReporter.test_system_report_successful` | دالة |
| `هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_فيتور_ريبورت` | `humbug.test_report.TestReporter.test_feature_report` | دالة |
| `هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_فيتور_ريبورت_نوت_ابلي_بلاكليست` | `humbug.test_report.TestReporter.test_feature_report_not_apply_blacklist` | دالة |
| `هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_كوستوم_ريبورت_سوكسيسفول` | `humbug.test_report.TestReporter.test_custom_report_successful` | دالة |
| `هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_كومباوند_ريبورت_سوكسيسفول` | `humbug.test_report.TestReporter.test_compound_report_successful` | دالة |
| `هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_ميتريكس_ريبورت` | `humbug.test_report.TestReporter.test_metrics_report` | دالة |
| `هومبوج_تيست_ريبورت_تيست_ريبورتير_تيست_ينف_ريبورت_سوكسيسفول` | `humbug.test_report.TestReporter.test_env_report_successful` | دالة |
| `هومبوج_تيست_ريبورت_تيست_ريبورتير_ضبط_وب` | `humbug.test_report.TestReporter.setUp` | دالة |
| `هومبوج_تيست_سيستيم_ينفورماتيون_تيست_جينيرات_سيستيم_ينفورماتيون` | `humbug.test_system_information.TestGenerateSystemInformation` | دالة |
| `هومبوج_تيست_سيستيم_ينفورماتيون_تيست_جينيرات_سيستيم_ينفورماتيون_تيست_جينيرات_سيستيم_ينفورماتيون` | `humbug.test_system_information.TestGenerateSystemInformation.test_generate_system_information` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت` | `humbug.test_consent.TestHumbugConsent` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تير_دون` | `humbug.test_consent.TestHumbugConsent.tearDown` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_أساس_كونسينت_افيرماتيف` | `humbug.test_consent.TestHumbugConsent.test_base_consent_affirmative` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_أساس_كونسينت_نيجاتيف` | `humbug.test_consent.TestHumbugConsent.test_base_consent_negative` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_برومبت_وسير_اكسيبت` | `humbug.test_consent.TestHumbugConsent.test_prompt_user_accept` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_برومبت_وسير_ريجيكت` | `humbug.test_consent.TestHumbugConsent.test_prompt_user_reject` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_برومبت_وسير_ينفاليد_ريسبونسيس` | `humbug.test_consent.TestHumbugConsent.test_prompt_user_invalid_responses` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_بوجير_عند` | `humbug.test_consent.TestHumbugConsent.test_bugger_on` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_بوجير_وف` | `humbug.test_consent.TestHumbugConsent.test_bugger_off` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_ديناميك_كونسينت_كل_الو` | `humbug.test_consent.TestHumbugConsent.test_dynamic_consent_all_allow` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_ديناميك_كونسينت_ميدل_ريجيكت_وبت_اوت_فار` | `humbug.test_consent.TestHumbugConsent.test_dynamic_consent_middle_reject_opt_out_var` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_ديناميك_كونسينت_ميدل_ريجيكت_وبت_ين_فار` | `humbug.test_consent.TestHumbugConsent.test_dynamic_consent_middle_reject_opt_in_var` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_ديناميك_كونسينت_ينفار_وبت_اوت_افيرماتيف` | `humbug.test_consent.TestHumbugConsent.test_dynamic_consent_envvar_opt_out_affirmative` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_ديناميك_كونسينت_ينفار_وبت_اوت_نوت_ضبط` | `humbug.test_consent.TestHumbugConsent.test_dynamic_consent_envvar_opt_out_not_set` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_ديناميك_كونسينت_ينفار_وبت_اوت_نيجاتيف` | `humbug.test_consent.TestHumbugConsent.test_dynamic_consent_envvar_opt_out_negative` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_ديناميك_كونسينت_ينفار_وبت_ين_افيرماتيف` | `humbug.test_consent.TestHumbugConsent.test_dynamic_consent_envvar_opt_in_affirmative` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_ديناميك_كونسينت_ينفار_وبت_ين_نوت_ضبط` | `humbug.test_consent.TestHumbugConsent.test_dynamic_consent_envvar_opt_in_not_set` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_تيست_ديناميك_كونسينت_ينفار_وبت_ين_نيجاتيف` | `humbug.test_consent.TestHumbugConsent.test_dynamic_consent_envvar_opt_in_negative` | دالة |
| `هومبوج_تيست_كونسينت_تيست_هومبوج_كونسينت_ضبط_وب` | `humbug.test_consent.TestHumbugConsent.setUp` | دالة |
| `هومبوج_ريبورت_بوجاوت_ونيكسبيكتيد_ستاتوس_ريسبونس` | `humbug.report.BugoutUnexpectedStatusResponse` | دالة |
| `هومبوج_ريبورت_ريبورت` | `humbug.report.Report` | دالة |
| `هومبوج_ريبورت_ريبورتير` | `humbug.report.Reporter` | دالة |
| `هومبوج_ريبورت_ريبورتير_بوبليش` | `humbug.report.Reporter.publish` | دالة |
| `هومبوج_ريبورت_موديس` | `humbug.report.Modes` | دالة |
| `هومبوج_ريبورت_هومبوج_ريبورتير` | `humbug.report.HumbugReporter` | دالة |
| `هومبوج_ريبورت_هومبوج_ريبورتير_انتظار` | `humbug.report.HumbugReporter.wait` | دالة |
| `هومبوج_ريبورت_هومبوج_ريبورتير_باكاجيس_ريبورت` | `humbug.report.HumbugReporter.packages_report` | دالة |
| `هومبوج_ريبورت_هومبوج_ريبورتير_بوبليش` | `humbug.report.HumbugReporter.publish` | دالة |
| `هومبوج_ريبورت_هومبوج_ريبورتير_تسجيل_ريبورت` | `humbug.report.HumbugReporter.logging_report` | دالة |
| `هومبوج_ريبورت_هومبوج_ريبورتير_خطأ_ريبورت` | `humbug.report.HumbugReporter.error_report` | دالة |
| `هومبوج_ريبورت_هومبوج_ريبورتير_ريكورد_استدعاء` | `humbug.report.HumbugReporter.record_call` | دالة |
| `هومبوج_ريبورت_هومبوج_ريبورتير_ريكورد_يرورس` | `humbug.report.HumbugReporter.record_errors` | دالة |
| `هومبوج_ريبورت_هومبوج_ريبورتير_سيتوب_لوجيرهوك` | `humbug.report.HumbugReporter.setup_loggerhook` | دالة |
| `هومبوج_ريبورت_هومبوج_ريبورتير_سيتوب_نوتيبوك_يكسيبثوك` | `humbug.report.HumbugReporter.setup_notebook_excepthook` | دالة |
| `هومبوج_ريبورت_هومبوج_ريبورتير_سيتوب_يكسيبثوك` | `humbug.report.HumbugReporter.setup_excepthook` | دالة |
| `هومبوج_ريبورت_هومبوج_ريبورتير_سيستيم_تاجس` | `humbug.report.HumbugReporter.system_tags` | دالة |
| `هومبوج_ريبورت_هومبوج_ريبورتير_سيستيم_ريبورت` | `humbug.report.HumbugReporter.system_report` | دالة |
| `هومبوج_ريبورت_هومبوج_ريبورتير_فيتور_ريبورت` | `humbug.report.HumbugReporter.feature_report` | دالة |
| `هومبوج_ريبورت_هومبوج_ريبورتير_كوستوم_ريبورت` | `humbug.report.HumbugReporter.custom_report` | دالة |
| `هومبوج_ريبورت_هومبوج_ريبورتير_كومباوند_ريبورت` | `humbug.report.HumbugReporter.compound_report` | دالة |
| `هومبوج_ريبورت_هومبوج_ريبورتير_ميتريكس_ريبورت` | `humbug.report.HumbugReporter.metrics_report` | دالة |
| `هومبوج_ريبورت_هومبوج_ريبورتير_ينف_ريبورت` | `humbug.report.HumbugReporter.env_report` | دالة |
| `هومبوج_سيستيم_ينفورماتيون_جينيرات` | `humbug.system_information.generate` | دالة |
| `هومبوج_سيستيم_ينفورماتيون_سيستيم_ينفورماتيون` | `humbug.system_information.SystemInformation` | دالة |
| `هومبوج_كونسينت_برومبت_وسير` | `humbug.consent.prompt_user` | دالة |
| `هومبوج_كونسينت_هومبوج_كونسينت` | `humbug.consent.HumbugConsent` | دالة |
| `هومبوج_كونسينت_هومبوج_كونسينت_تشيك` | `humbug.consent.HumbugConsent.check` | دالة |
| `هومبوج_كونسينت_ينفيرونمينت_فاريابل_وبت_اوت` | `humbug.consent.environment_variable_opt_out` | دالة |
| `هومبوج_كونسينت_ينفيرونمينت_فاريابل_وبت_ين` | `humbug.consent.environment_variable_opt_in` | دالة |
| `هومبوج_وتيلس_جلب_افتح_فيليس_ميتريكس` | `humbug.utils.get_open_files_metrics` | دالة |
| `هومبوج_وتيلس_جلب_بروسيسيس_ميتريكس` | `humbug.utils.get_processes_metrics` | دالة |
| `هومبوج_وتيلس_جلب_ثريد_ميتريكس` | `humbug.utils.get_thread_metrics` | دالة |
| `هومبوج_وتيلس_جلب_جبو_ميتريكس` | `humbug.utils.get_gpu_metrics` | دالة |
| `هومبوج_وتيلس_جلب_ديسك_ميتريكس` | `humbug.utils.get_disk_metrics` | دالة |
| `هومبوج_وتيلس_جلب_كبو_ميتريكس` | `humbug.utils.get_cpu_metrics` | دالة |
| `هومبوج_وتيلس_جلب_ميموري_ميتريكس` | `humbug.utils.get_memory_metrics` | دالة |
| `هومبوج_وتيلس_جلب_نيتورك_ميتريكس` | `humbug.utils.get_network_metrics` | دالة |
| `هومبوج_ريبورت_افتراضي_URL` | `humbug.report.DEFAULT_URL` | ثابت |
| `هومبوج_كونسينت_هومبوج_كونسينت_بوجير_OFF` | `humbug.consent.HumbugConsent.BUGGER_OFF` | ثابت |
