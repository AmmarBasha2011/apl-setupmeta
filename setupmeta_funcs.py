"""مولّد تلقائياً — مكتبة setupmeta لـ APL.

مكتبة setupmeta للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية setupmeta، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SETUPMETA_FUNCS = {
    "سيتوبميتا_أول_كلمة": "setupmeta.first_word",
    "سيتوبميتا_إلى_صحيح": "setupmeta.to_int",
    "سيتوبميتا_ابورت": "setupmeta.abort",
    "سيتوبميتا_بروجيكت_مسار": "setupmeta.project_path",
    "سيتوبميتا_تراك": "setupmeta.trace",
    "سيتوبميتا_تيمب_ريساورك": "setupmeta.temp_resource",
    "سيتوبميتا_جد_ريكويريمينتس": "setupmeta.find_requirements",
    "سيتوبميتا_جلب_كلمات": "setupmeta.get_words",
    "سيتوبميتا_ريبريسينتيد_ارجس": "setupmeta.represented_args",
    "سيتوبميتا_ريدلينيس": "setupmeta.readlines",
    "سيتوبميتا_ريق_ينتري": "setupmeta.ReqEntry",
    "سيتوبميتا_ريكويريمينتس": "setupmeta.Requirements",
    "سيتوبميتا_ريكويريمينتس_فروم_ملف": "setupmeta.requirements_from_file",
    "سيتوبميتا_ريكويريمينتس_فروم_نص": "setupmeta.requirements_from_text",
    "سيتوبميتا_ريكويريمينتس_ملف": "setupmeta.RequirementsFile",
    "سيتوبميتا_ريكويريمينتس_ملف_سكان": "setupmeta.RequirementsFile.scan",
    "سيتوبميتا_ريكويريمينتس_ملف_فروم_أسطر": "setupmeta.RequirementsFile.from_lines",
    "سيتوبميتا_ريكويريمينتس_ملف_فروم_ملف": "setupmeta.RequirementsFile.from_file",
    "سيتوبميتا_ريكويريمينتس_ملف_فيناليز": "setupmeta.RequirementsFile.finalize",
    "سيتوبميتا_ريلاتيف_مسار": "setupmeta.relative_path",
    "سيتوبميتا_ستاندارد_ريق": "setupmeta.standard_req",
    "سيتوبميتا_ستريب_داش": "setupmeta.strip_dash",
    "سيتوبميتا_سترينجيفي": "setupmeta.stringify",
    "سيتوبميتا_سكم_جيت": "setupmeta.scm.Git",
    "سيتوبميتا_سكم_جيت_ابلي_تاج": "setupmeta.scm.Git.apply_tag",
    "سيتوبميتا_سكم_جيت_بارسيد_جيت_ديسكريب": "setupmeta.scm.Git.parsed_git_describe",
    "سيتوبميتا_سكم_جيت_جلب_برانتش": "setupmeta.scm.Git.get_branch",
    "سيتوبميتا_سكم_جيت_جلب_ديف_ريبورت": "setupmeta.scm.Git.get_diff_report",
    "سيتوبميتا_سكم_جيت_جلب_فيرسيون": "setupmeta.scm.Git.get_version",
    "سيتوبميتا_سكم_جيت_جيت_اوتبوت": "setupmeta.scm.Git.git_output",
    "سيتوبميتا_سكم_جيت_جيت_ديسكريب_اوتبوت": "setupmeta.scm.Git.git_describe_output",
    "سيتوبميتا_سكم_جيت_ريموت_تاجس": "setupmeta.scm.Git.remote_tags",
    "سيتوبميتا_سكم_جيت_شاولد_يجنور_خطأ": "setupmeta.scm.Git.should_ignore_error",
    "سيتوبميتا_سكم_جيت_شغّل_بروجرام": "setupmeta.scm.Git.run_program",
    "سيتوبميتا_سكم_جيت_شغّل_جيت": "setupmeta.scm.Git.run_git",
    "سيتوبميتا_سكم_جيت_كوميت_فيليس": "setupmeta.scm.Git.commit_files",
    "سيتوبميتا_سكم_جيت_لوكال_تاجس": "setupmeta.scm.Git.local_tags",
    "سيتوبميتا_سكم_جيت_هل_ديرتي": "setupmeta.scm.Git.is_dirty",
    "سيتوبميتا_سكم_جيت_يملك_وريجين": "setupmeta.scm.Git.has_origin",
    "سيتوبميتا_سكم_سكم": "setupmeta.scm.Scm",
    "سيتوبميتا_سكم_سكم_ابلي_تاج": "setupmeta.scm.Scm.apply_tag",
    "سيتوبميتا_سكم_سكم_جلب_برانتش": "setupmeta.scm.Scm.get_branch",
    "سيتوبميتا_سكم_سكم_جلب_ديف_ريبورت": "setupmeta.scm.Scm.get_diff_report",
    "سيتوبميتا_سكم_سكم_جلب_فيرسيون": "setupmeta.scm.Scm.get_version",
    "سيتوبميتا_سكم_سكم_ريموت_تاجس": "setupmeta.scm.Scm.remote_tags",
    "سيتوبميتا_سكم_سكم_كوميت_فيليس": "setupmeta.scm.Scm.commit_files",
    "سيتوبميتا_سكم_سكم_لوكال_تاجس": "setupmeta.scm.Scm.local_tags",
    "سيتوبميتا_سكم_سكم_هل_ديرتي": "setupmeta.scm.Scm.is_dirty",
    "سيتوبميتا_سكم_سنابشوت": "setupmeta.scm.Snapshot",
    "سيتوبميتا_سكم_سنابشوت_جلب_برانتش": "setupmeta.scm.Snapshot.get_branch",
    "سيتوبميتا_سكم_سنابشوت_جلب_فيرسيون": "setupmeta.scm.Snapshot.get_version",
    "سيتوبميتا_سكم_سنابشوت_هل_ديرتي": "setupmeta.scm.Snapshot.is_dirty",
    "سيتوبميتا_سكم_فيرسيون": "setupmeta.scm.Version",
    "سيتوبميتا_شغّل_بروجرام": "setupmeta.run_program",
    "سيتوبميتا_شغّل_نتيجة": "setupmeta.RunResult",
    "سيتوبميتا_شغّل_نتيجة_تراك_ميساج": "setupmeta.RunResult.trace_message",
    "سيتوبميتا_شغّل_نتيجة_ريكوير_سوكسيس": "setupmeta.RunResult.require_success",
    "سيتوبميتا_شورت": "setupmeta.short",
    "سيتوبميتا_فول_مسار_ذاكرة_مؤقتة": "setupmeta.FullPathCache",
    "سيتوبميتا_فول_مسار_ذاكرة_مؤقتة_وهيتش": "setupmeta.FullPathCache.which",
    "سيتوبميتا_فيرسيون_كومبونينتس": "setupmeta.version_components",
    "سيتوبميتا_فيرسيونينج_بروجيكت_سكم": "setupmeta.versioning.project_scm",
    "سيتوبميتا_فيرسيونينج_جد_سكم_روت": "setupmeta.versioning.find_scm_root",
    "سيتوبميتا_فيرسيونينج_ستراتيجي": "setupmeta.versioning.Strategy",
    "سيتوبميتا_فيرسيونينج_ستراتيجي_بومبيد": "setupmeta.versioning.Strategy.bumped",
    "سيتوبميتا_فيرسيونينج_ستراتيجي_بيتس": "setupmeta.versioning.Strategy.bits",
    "سيتوبميتا_فيرسيونينج_ستراتيجي_رينديريد": "setupmeta.versioning.Strategy.rendered",
    "سيتوبميتا_فيرسيونينج_ستراتيجي_رينديريد_بيتس": "setupmeta.versioning.Strategy.rendered_bits",
    "سيتوبميتا_فيرسيونينج_ستراتيجي_فروم_ميتا": "setupmeta.versioning.Strategy.from_meta",
    "سيتوبميتا_فيرسيونينج_ستراتيجي_فورماتيد": "setupmeta.versioning.Strategy.formatted",
    "سيتوبميتا_فيرسيونينج_فيرسيون_بيت": "setupmeta.versioning.VersionBit",
    "سيتوبميتا_فيرسيونينج_فيرسيون_بيت_اوتو_بومبيد": "setupmeta.versioning.VersionBit.auto_bumped",
    "سيتوبميتا_فيرسيونينج_فيرسيون_بيت_رينديريد": "setupmeta.versioning.VersionBit.rendered",
    "سيتوبميتا_فيرسيونينج_فيرسيون_بيت_رينديريد_اتر": "setupmeta.versioning.VersionBit.rendered_attr",
    "سيتوبميتا_فيرسيونينج_فيرسيون_بيت_رينديريد_اتر_اوتو_بومبيد": "setupmeta.versioning.VersionBit.rendered_attr_auto_bumped",
    "سيتوبميتا_فيرسيونينج_فيرسيون_بيت_رينديريد_كونستانت": "setupmeta.versioning.VersionBit.rendered_constant",
    "سيتوبميتا_فيرسيونينج_فيرسيون_بيت_رينديريد_ينف_فار": "setupmeta.versioning.VersionBit.rendered_env_var",
    "سيتوبميتا_فيرسيونينج_فيرسيونينج": "setupmeta.versioning.Versioning",
    "سيتوبميتا_فيرسيونينج_فيرسيونينج_اوتو_فيل_فيرسيون": "setupmeta.versioning.Versioning.auto_fill_version",
    "سيتوبميتا_فيرسيونينج_فيرسيونينج_بومب": "setupmeta.versioning.Versioning.bump",
    "سيتوبميتا_فيرسيونينج_فيرسيونينج_جلب_بومب": "setupmeta.versioning.Versioning.get_bump",
    "سيتوبميتا_فيرسيونينج_فيرسيونينج_حدّث_ساورسيس": "setupmeta.versioning.Versioning.update_sources",
    "سيتوبميتا_فيرسيونينج_فيرسيونينج_فيريفي_ريموت_تاجس": "setupmeta.versioning.Versioning.verify_remote_tags",
    "سيتوبميتا_فيرسيونينج_وبداتيد_سطر": "setupmeta.versioning.updated_line",
    "سيتوبميتا_كرر_ريق_تكست": "setupmeta.iterate_req_txt",
    "سيتوبميتا_كوتيد": "setupmeta.quoted",
    "سيتوبميتا_كورينت_فولدير": "setupmeta.current_folder",
    "سيتوبميتا_كوماندس_الأطول_سطر": "setupmeta.commands.longest_line",
    "سيتوبميتا_كوماندس_تشيك_كوماند": "setupmeta.commands.CheckCommand",
    "سيتوبميتا_كوماندس_تشيك_كوماند_شغّل": "setupmeta.commands.CheckCommand.run",
    "سيتوبميتا_كوماندس_تشيك_كوماند_فيناليز_خيارات": "setupmeta.commands.CheckCommand.finalize_options",
    "سيتوبميتا_كوماندس_تشيك_كوماند_ينيتياليز_خيارات": "setupmeta.commands.CheckCommand.initialize_options",
    "سيتوبميتا_كوماندس_عدد": "setupmeta.commands.count",
    "سيتوبميتا_كوماندس_فيرسيون_كوماند": "setupmeta.commands.VersionCommand",
    "سيتوبميتا_كوماندس_فيرسيون_كوماند_شغّل": "setupmeta.commands.VersionCommand.run",
    "سيتوبميتا_كوماندس_فيرسيون_كوماند_فيناليز_خيارات": "setupmeta.commands.VersionCommand.finalize_options",
    "سيتوبميتا_كوماندس_فيرسيون_كوماند_ينيتياليز_خيارات": "setupmeta.commands.VersionCommand.initialize_options",
    "سيتوبميتا_كوماندس_ميتا_كوماند": "setupmeta.commands.MetaCommand",
    "سيتوبميتا_كوماندس_يكسبلين_كوماند": "setupmeta.commands.ExplainCommand",
    "سيتوبميتا_كوماندس_يكسبلين_كوماند_تشيك_ريكوميند": "setupmeta.commands.ExplainCommand.check_recommend",
    "سيتوبميتا_كوماندس_يكسبلين_كوماند_ريبريسينتيد_ريق": "setupmeta.commands.ExplainCommand.represented_req",
    "سيتوبميتا_كوماندس_يكسبلين_كوماند_شغّل": "setupmeta.commands.ExplainCommand.run",
    "سيتوبميتا_كوماندس_يكسبلين_كوماند_شو_ديبيندينسيس": "setupmeta.commands.ExplainCommand.show_dependencies",
    "سيتوبميتا_كوماندس_يكسبلين_كوماند_شو_ريكويريمينتس": "setupmeta.commands.ExplainCommand.show_requirements",
    "سيتوبميتا_كوماندس_يكسبلين_كوماند_شو_يكسبانديد_بيثون": "setupmeta.commands.ExplainCommand.show_expanded_python",
    "سيتوبميتا_كوماندس_يكسبلين_كوماند_فيناليز_خيارات": "setupmeta.commands.ExplainCommand.finalize_options",
    "سيتوبميتا_كوماندس_يكسبلين_كوماند_ينيتياليز_خيارات": "setupmeta.commands.ExplainCommand.initialize_options",
    "سيتوبميتا_كونتينت_جد_كونتينتس": "setupmeta.content.find_contents",
    "سيتوبميتا_كونتينت_حمّل_ريدم": "setupmeta.content.load_readme",
    "سيتوبميتا_كونتينت_حمّل_كونتينتس": "setupmeta.content.load_contents",
    "سيتوبميتا_كونتينت_ريسولفيد_باثس": "setupmeta.content.resolved_paths",
    "سيتوبميتا_كونسول": "setupmeta.Console",
    "سيتوبميتا_كونسول_كولومنس": "setupmeta.Console.columns",
    "سيتوبميتا_ليستيفي": "setupmeta.listify",
    "سيتوبميتا_ليسينس_ديتيرمينيد_ليسينس": "setupmeta.license.determined_license",
    "سيتوبميتا_ليسينس_ليسينس": "setupmeta.license.License",
    "سيتوبميتا_ليسينس_ليسينس_طابق": "setupmeta.license.License.match",
    "سيتوبميتا_موديل_باكاج_معلومات": "setupmeta.model.PackageInfo",
    "سيتوبميتا_موديل_باكاج_معلومات_تشيكيد_ملف": "setupmeta.model.PackageInfo.checked_file",
    "سيتوبميتا_موديل_باكاج_معلومات_جلب_ريكويريمينتس": "setupmeta.model.PackageInfo.get_requirements",
    "سيتوبميتا_موديل_باكاج_معلومات_حمّل_مور_معلومات": "setupmeta.model.PackageInfo.load_more_info",
    "سيتوبميتا_موديل_بيثونيفيد_اسم": "setupmeta.model.pythonified_name",
    "سيتوبميتا_موديل_جلب_بيب": "setupmeta.model.get_pip",
    "سيتوبميتا_موديل_ديفينيتيون": "setupmeta.model.Definition",
    "سيتوبميتا_موديل_ديفينيتيون_أضف": "setupmeta.model.Definition.add",
    "سيتوبميتا_موديل_ديفينيتيون_ميرج_ساورسيس": "setupmeta.model.Definition.merge_sources",
    "سيتوبميتا_موديل_ديفينيتيون_ينتري": "setupmeta.model.DefinitionEntry",
    "سيتوبميتا_موديل_سيتوب_ميتا": "setupmeta.model.SetupMeta",
    "سيتوبميتا_موديل_سيتوب_ميتا_اوتو_ادجوست": "setupmeta.model.SetupMeta.auto_adjust",
    "سيتوبميتا_موديل_سيتوب_ميتا_اوتو_فيل": "setupmeta.model.SetupMeta.auto_fill",
    "سيتوبميتا_موديل_سيتوب_ميتا_اوتو_فيل_تضمين_باكاج_بيانات": "setupmeta.model.SetupMeta.auto_fill_include_package_data",
    "سيتوبميتا_موديل_سيتوب_ميتا_اوتو_فيل_ريكويريس": "setupmeta.model.SetupMeta.auto_fill_requires",
    "سيتوبميتا_موديل_سيتوب_ميتا_اوتو_فيل_لونج_ديسكريبتيون": "setupmeta.model.SetupMeta.auto_fill_long_description",
    "سيتوبميتا_موديل_سيتوب_ميتا_اوتو_فيل_ليسينس": "setupmeta.model.SetupMeta.auto_fill_license",
    "سيتوبميتا_موديل_سيتوب_ميتا_اوتو_فيل_ينتري_بوينتس": "setupmeta.model.SetupMeta.auto_fill_entry_points",
    "سيتوبميتا_موديل_سيتوب_ميتا_بريبروسيس": "setupmeta.model.SetupMeta.preprocess",
    "سيتوبميتا_موديل_سيتوب_ميتا_جد_بروجيكت_دير": "setupmeta.model.SetupMeta.find_project_dir",
    "سيتوبميتا_موديل_سيتوب_ميتا_ريسولفيد_ورل": "setupmeta.model.SetupMeta.resolved_url",
    "سيتوبميتا_موديل_سيتوب_ميتا_فيل_ورلس": "setupmeta.model.SetupMeta.fill_urls",
    "سيتوبميتا_موديل_سيتوب_ميتا_فيناليز": "setupmeta.model.SetupMeta.finalize",
    "سيتوبميتا_موديل_سيتوب_ميتا_يكستراكت_شورت_ديسكريبتيون": "setupmeta.model.SetupMeta.extract_short_description",
    "سيتوبميتا_موديل_سيتوب_ميتا_يكستراكت_يميل": "setupmeta.model.SetupMeta.extract_email",
    "سيتوبميتا_موديل_سيتينجس": "setupmeta.model.Settings",
    "سيتوبميتا_موديل_سيتينجس_أضف_ديفينيتيون": "setupmeta.model.Settings.add_definition",
    "سيتوبميتا_موديل_سيتينجس_إلى_قاموس": "setupmeta.model.Settings.to_dict",
    "سيتوبميتا_موديل_سيتينجس_قيمة": "setupmeta.model.Settings.value",
    "سيتوبميتا_موديل_سيتينجس_ميرج": "setupmeta.model.Settings.merge",
    "سيتوبميتا_موديل_سيمبل_مودول": "setupmeta.model.SimpleModule",
    "سيتوبميتا_موديل_سيمبل_مودول_أضف_زوج": "setupmeta.model.SimpleModule.add_pair",
    "سيتوبميتا_موديل_سيمبل_مودول_سكان_دوكسترينج": "setupmeta.model.SimpleModule.scan_docstring",
    "سيتوبميتا_موديل_سيمبل_مودول_سكان_سطر": "setupmeta.model.SimpleModule.scan_line",
    "سيتوبميتا_موديل_كونتينت_نوع_فروم_فيلينام": "setupmeta.model.content_type_from_filename",
    "سيتوبميتا_موديل_هل_سيتوب_بي_مسار": "setupmeta.model.is_setup_py_path",
    "سيتوبميتا_ميتا_ديفس": "setupmeta.MetaDefs",
    "سيتوبميتا_ميتا_ديفس_جلب_فيلد": "setupmeta.MetaDefs.get_field",
    "سيتوبميتا_ميتا_ديفس_ديست_إلى_قاموس": "setupmeta.MetaDefs.dist_to_dict",
    "سيتوبميتا_ميتا_ديفس_ريجيستير_كوماند": "setupmeta.MetaDefs.register_command",
    "سيتوبميتا_ميتا_ديفس_ضبط_فيلد": "setupmeta.MetaDefs.set_field",
    "سيتوبميتا_ميتا_ديفس_فيل_ديست": "setupmeta.MetaDefs.fill_dist",
    "سيتوبميتا_ميتا_كوماند_ينيت": "setupmeta.meta_command_init",
    "سيتوبميتا_نون_كرر": "setupmeta.non_repeat",
    "سيتوبميتا_هوك_بارس_كوماند_سطر": "setupmeta.hook.parse_command_line",
    "سيتوبميتا_هوك_ريجيستير_كيورد": "setupmeta.hook.register_keyword",
    "سيتوبميتا_هوك_فيناليز_ديست": "setupmeta.hook.finalize_dist",
    "سيتوبميتا_وارن": "setupmeta.warn",
    "سيتوبميتا_وساج_خطأ": "setupmeta.UsageError",
}

SETUPMETA_CONSTS = {
    "سيتوبميتا_PKGID": "setupmeta.PKGID",
    "سيتوبميتا_SCM_ديسكريب": "setupmeta.SCM_DESCRIBE",
    "سيتوبميتا_USER_HOME": "setupmeta.USER_HOME",
    "سيتوبميتا_بلاتفورم": "setupmeta.PLATFORM",
    "سيتوبميتا_بينيد": "setupmeta.PINNED",
    "سيتوبميتا_فيرسيون_FILE": "setupmeta.VERSION_FILE",
    "سيتوبميتا_فيرسيونينج_افتراضي_برانتشيس": "setupmeta.versioning.DEFAULT_BRANCHES",
    "سيتوبميتا_مجرد": "setupmeta.ABSTRACT",
    "سيتوبميتا_موديل_PKGID": "setupmeta.model.PKGID",
    "سيتوبميتا_موديل_يكسبليسيت": "setupmeta.model.EXPLICIT",
    "سيتوبميتا_ينديريكت": "setupmeta.INDIRECT",
}

IMPORT_MODULES = ['setupmeta', 'setupmeta.commands', 'setupmeta.content', 'setupmeta.hook', 'setupmeta.license', 'setupmeta.model', 'setupmeta.scm', 'setupmeta.versioning']
IMPORT_CHECK = r"(?<![\w.])(?:setupmeta)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SETUPMETA_HELP = [
    "# setupmeta - مكتبة setupmeta للغة APL",
]

_SETUPMETA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _setupmeta_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SETUPMETA_CONSTS:
        return SETUPMETA_CONSTS[word]
    if word in SETUPMETA_FUNCS:
        return SETUPMETA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SETUPMETA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SETUPMETA_TOKEN.sub(_setupmeta_replace, text)
