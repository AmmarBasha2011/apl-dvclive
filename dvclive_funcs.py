"""مولّد تلقائياً — مكتبة dvclive لـ APL.

مكتبة dvclive للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dvclive، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DVCLIVE_FUNCS = {
    "دفكليف_بلوتس_أساس_بيانات": "dvclive.plots.base.Data",
    "دفكليف_بلوتس_أساس_بيانات_فرّغ": "dvclive.plots.base.Data.dump",
    "دفكليف_بلوتس_أساس_بيانات_كاولد_سجل": "dvclive.plots.base.Data.could_log",
    "دفكليف_بلوتس_سكليرن_SK_ليرن_بلوت": "dvclive.plots.sklearn.SKLearnPlot",
    "دفكليف_بلوتس_سكليرن_SK_ليرن_بلوت_كاولد_سجل": "dvclive.plots.sklearn.SKLearnPlot.could_log",
    "دفكليف_بلوتس_سكليرن_بريسيسيون_ريكال": "dvclive.plots.sklearn.PrecisionRecall",
    "دفكليف_بلوتس_سكليرن_بريسيسيون_ريكال_فرّغ": "dvclive.plots.sklearn.PrecisionRecall.dump",
    "دفكليف_بلوتس_سكليرن_ديت": "dvclive.plots.sklearn.Det",
    "دفكليف_بلوتس_سكليرن_ديت_فرّغ": "dvclive.plots.sklearn.Det.dump",
    "دفكليف_بلوتس_سكليرن_روك": "dvclive.plots.sklearn.Roc",
    "دفكليف_بلوتس_سكليرن_روك_فرّغ": "dvclive.plots.sklearn.Roc.dump",
    "دفكليف_بلوتس_سكليرن_كاليبراتيون": "dvclive.plots.sklearn.Calibration",
    "دفكليف_بلوتس_سكليرن_كاليبراتيون_فرّغ": "dvclive.plots.sklearn.Calibration.dump",
    "دفكليف_بلوتس_سكليرن_كونفوسيون_ماتريكس": "dvclive.plots.sklearn.ConfusionMatrix",
    "دفكليف_بلوتس_سكليرن_كونفوسيون_ماتريكس_فرّغ": "dvclive.plots.sklearn.ConfusionMatrix.dump",
    "دفكليف_بلوتس_كوستوم_كوستوم_بلوت": "dvclive.plots.custom.CustomPlot",
    "دفكليف_بلوتس_كوستوم_كوستوم_بلوت_فرّغ": "dvclive.plots.custom.CustomPlot.dump",
    "دفكليف_بلوتس_كوستوم_كوستوم_بلوت_كاولد_سجل": "dvclive.plots.custom.CustomPlot.could_log",
    "دفكليف_بلوتس_متري_متري": "dvclive.plots.metric.Metric",
    "دفكليف_بلوتس_متري_متري_فرّغ": "dvclive.plots.metric.Metric.dump",
    "دفكليف_بلوتس_متري_متري_كاولد_سجل": "dvclive.plots.metric.Metric.could_log",
    "دفكليف_بلوتس_وتيلس_نومبي_ينكودير": "dvclive.plots.utils.NumpyEncoder",
    "دفكليف_بلوتس_وتيلس_نومبي_ينكودير_افتراضي": "dvclive.plots.utils.NumpyEncoder.default",
    "دفكليف_بلوتس_يماج_يماج": "dvclive.plots.image.Image",
    "دفكليف_بلوتس_يماج_يماج_فرّغ": "dvclive.plots.image.Image.dump",
    "دفكليف_بلوتس_يماج_يماج_كاولد_سجل": "dvclive.plots.image.Image.could_log",
    "دفكليف_خطأ_دفك_ليف_خطأ": "dvclive.error.DvcLiveError",
    "دفكليف_خطأ_ينفاليد_باراميتير_نوع_خطأ": "dvclive.error.InvalidParameterTypeError",
    "دفكليف_خطأ_ينفاليد_بلوت_نوع_خطأ": "dvclive.error.InvalidPlotTypeError",
    "دفكليف_خطأ_ينفاليد_بيانات_نوع_خطأ": "dvclive.error.InvalidDataTypeError",
    "دفكليف_خطأ_ينفاليد_دفسيامل_خطأ": "dvclive.error.InvalidDvcyamlError",
    "دفكليف_خطأ_ينفاليد_ريبورت_نمط_خطأ": "dvclive.error.InvalidReportModeError",
    "دفكليف_خطأ_ينفاليد_يماج_اسم_خطأ": "dvclive.error.InvalidImageNameError",
    "دفكليف_دفك_جد_وفيرلابينج_ستاج": "dvclive.dvc.find_overlapping_stage",
    "دفكليف_دفك_جلب_دفك_ريبو": "dvclive.dvc.get_dvc_repo",
    "دفكليف_دفك_جلب_يكسب_اسم": "dvclive.dvc.get_exp_name",
    "دفكليف_دفك_حدّث_دفسيامل": "dvclive.dvc.update_dvcyaml",
    "دفكليف_دفك_ماك_دفسيامل": "dvclive.dvc.make_dvcyaml",
    "دفكليف_دفك_ينسور_دير_هل_تراكيد": "dvclive.dvc.ensure_dir_is_tracked",
    "دفكليف_ريبورت_جلب_بارامس_رينديريرس": "dvclive.report.get_params_renderers",
    "دفكليف_ريبورت_جلب_سكالار_رينديريرس": "dvclive.report.get_scalar_renderers",
    "دفكليف_ريبورت_جلب_سكليرن_بلوت_رينديريرس": "dvclive.report.get_sklearn_plot_renderers",
    "دفكليف_ريبورت_جلب_كوستوم_بلوت_رينديريرس": "dvclive.report.get_custom_plot_renderers",
    "دفكليف_ريبورت_جلب_ميتريكس_رينديريرس": "dvclive.report.get_metrics_renderers",
    "دفكليف_ريبورت_جلب_يماج_رينديريرس": "dvclive.report.get_image_renderers",
    "دفكليف_ريبورت_ماك_ريبورت": "dvclive.report.make_report",
    "دفكليف_ستوديو_جلب_دفك_ستوديو_إعداد": "dvclive.studio.get_dvc_studio_config",
    "دفكليف_ستوديو_ينكريمينت_نوم_بوينتس_سينت_إلى_ستوديو": "dvclive.studio.increment_num_points_sent_to_studio",
    "دفكليف_سيرياليز_YAML_خطأ": "dvclive.serialize.YAMLError",
    "دفكليف_سيرياليز_YAML_ملف_كوروبتيد_خطأ": "dvclive.serialize.YAMLFileCorruptedError",
    "دفكليف_سيرياليز_جلب_يامل": "dvclive.serialize.get_yaml",
    "دفكليف_سيرياليز_حمّل_يامل": "dvclive.serialize.load_yaml",
    "دفكليف_سيرياليز_فرّغ_جسون": "dvclive.serialize.dump_json",
    "دفكليف_سيرياليز_فرّغ_يامل": "dvclive.serialize.dump_yaml",
    "دفكليف_سيرياليز_ماك_دير": "dvclive.serialize.make_dir",
    "دفكليف_فابريك_DVC_ليف_لوجير": "dvclive.fabric.DVCLiveLogger",
    "دفكليف_فابريك_DVC_ليف_لوجير_سجل_ميتريكس": "dvclive.fabric.DVCLiveLogger.log_metrics",
    "دفكليف_فابريك_DVC_ليف_لوجير_سجل_هيبيربارامس": "dvclive.fabric.DVCLiveLogger.log_hyperparams",
    "دفكليف_فابريك_DVC_ليف_لوجير_فيناليز": "dvclive.fabric.DVCLiveLogger.finalize",
    "دفكليف_فسكود_كلينوب_دفكليف_ستيب_كومبليتيد": "dvclive.vscode.cleanup_dvclive_step_completed",
    "دفكليف_فسكود_مارك_دفكليف_ستيب_كومبليتيد": "dvclive.vscode.mark_dvclive_step_completed",
    "دفكليف_فسكود_مارك_دفكليف_فقط_ستارتيد": "dvclive.vscode.mark_dvclive_only_started",
    "دفكليف_فسكود_مارك_دفكليف_فقط_ينديد": "dvclive.vscode.mark_dvclive_only_ended",
    "دفكليف_لجبم_DVC_ليف_رد_نداء": "dvclive.lgbm.DVCLiveCallback",
    "دفكليف_ليغتنينج_DVC_ليف_لوجير": "dvclive.lightning.DVCLiveLogger",
    "دفكليف_ليغتنينج_DVC_ليف_لوجير_بعد_ساف_تشيكبوينت": "dvclive.lightning.DVCLiveLogger.after_save_checkpoint",
    "دفكليف_ليغتنينج_DVC_ليف_لوجير_سجل_ميتريكس": "dvclive.lightning.DVCLiveLogger.log_metrics",
    "دفكليف_ليغتنينج_DVC_ليف_لوجير_فيناليز": "dvclive.lightning.DVCLiveLogger.finalize",
    "دفكليف_ليف_ليف": "dvclive.live.Live",
    "دفكليف_ليف_ليف_اقرأ_ستيب": "dvclive.live.Live.read_step",
    "دفكليف_ليف_ليف_اقرأ_لاتيست": "dvclive.live.Live.read_latest",
    "دفكليف_ليف_ليف_التالي_ستيب": "dvclive.live.Live.next_step",
    "دفكليف_ليف_ليف_بوست_بيانات_إلى_ستوديو": "dvclive.live.Live.post_data_to_studio",
    "دفكليف_ليف_ليف_تزامن": "dvclive.live.Live.sync",
    "دفكليف_ليف_ليف_ذاكرة_مؤقتة": "dvclive.live.Live.cache",
    "دفكليف_ليف_ليف_ساف_دفك_يكسب": "dvclive.live.Live.save_dvc_exp",
    "دفكليف_ليف_ليف_سجل_ارتيفاكت": "dvclive.live.Live.log_artifact",
    "دفكليف_ليف_ليف_سجل_بارام": "dvclive.live.Live.log_param",
    "دفكليف_ليف_ليف_سجل_بارامس": "dvclive.live.Live.log_params",
    "دفكليف_ليف_ليف_سجل_بلوت": "dvclive.live.Live.log_plot",
    "دفكليف_ليف_ليف_سجل_سكليرن_بلوت": "dvclive.live.Live.log_sklearn_plot",
    "دفكليف_ليف_ليف_سجل_متري": "dvclive.live.Live.log_metric",
    "دفكليف_ليف_ليف_سجل_يماج": "dvclive.live.Live.log_image",
    "دفكليف_ليف_ليف_ماك_دفسيامل": "dvclive.live.Live.make_dvcyaml",
    "دفكليف_ليف_ليف_ماك_ريبورت": "dvclive.live.Live.make_report",
    "دفكليف_ليف_ليف_ماك_سوماري": "dvclive.live.Live.make_summary",
    "دفكليف_ليف_ليف_مونيتور_سيستيم": "dvclive.live.Live.monitor_system",
    "دفكليف_ليف_ليف_نهاية": "dvclive.live.Live.end",
    "دفكليف_هوجينجفاك_DVC_ليف_رد_نداء": "dvclive.huggingface.DVCLiveCallback",
    "دفكليف_هوجينجفاك_DVC_ليف_رد_نداء_عند_ترين_بداية": "dvclive.huggingface.DVCLiveCallback.on_train_begin",
    "دفكليف_هوجينجفاك_DVC_ليف_رد_نداء_عند_ترين_نهاية": "dvclive.huggingface.DVCLiveCallback.on_train_end",
    "دفكليف_هوجينجفاك_DVC_ليف_رد_نداء_عند_ساف": "dvclive.huggingface.DVCLiveCallback.on_save",
    "دفكليف_هوجينجفاك_DVC_ليف_رد_نداء_عند_سجل": "dvclive.huggingface.DVCLiveCallback.on_log",
    "دفكليف_وبتونا_DVC_ليف_رد_نداء": "dvclive.optuna.DVCLiveCallback",
    "دفكليف_وتيلس_اقرأ_لاتيست": "dvclive.utils.read_latest",
    "دفكليف_وتيلس_اقرأ_هيستوري": "dvclive.utils.read_history",
    "دفكليف_وتيلس_بارس_تسف": "dvclive.utils.parse_tsv",
    "دفكليف_وتيلس_بارس_جسون": "dvclive.utils.parse_json",
    "دفكليف_وتيلس_بارس_ميتريكس": "dvclive.utils.parse_metrics",
    "دفكليف_وتيلس_ريل_مسار": "dvclive.utils.rel_path",
    "دفكليف_وتيلس_ستاندارديز_متري_اسم": "dvclive.utils.standardize_metric_name",
    "دفكليف_وتيلس_شغّل_ونك": "dvclive.utils.run_once",
    "دفكليف_وتيلس_كاتش_اند_وارن": "dvclive.utils.catch_and_warn",
    "دفكليف_وتيلس_كلين_اند_انسخ_ينتو": "dvclive.utils.clean_and_copy_into",
    "دفكليف_وتيلس_كونفيرت_داتابوينتس_إلى_قائمة_من_ديكتس": "dvclive.utils.convert_datapoints_to_list_of_dicts",
    "دفكليف_وتيلس_ماتبلوتليب_ينستاليد": "dvclive.utils.matplotlib_installed",
    "دفكليف_وتيلس_يسينستانك_ويثاوت_يمبورت": "dvclive.utils.isinstance_without_import",
    "دفكليف_وتيلس_ينسيد_كولاب": "dvclive.utils.inside_colab",
    "دفكليف_وتيلس_ينسيد_نوتيبوك": "dvclive.utils.inside_notebook",
    "دفكليف_وتيلس_ينف_2_منطقي": "dvclive.utils.env2bool",
}

DVCLIVE_CONSTS = {
    "دفكليف_دفك_TYPE_تشيكينج": "dvclive.dvc.TYPE_CHECKING",
    "دفكليف_ريبورت_BLANK_نوتيبوك_ريبورت": "dvclive.report.BLANK_NOTEBOOK_REPORT",
    "دفكليف_ريبورت_TYPE_تشيكينج": "dvclive.report.TYPE_CHECKING",
    "دفكليف_ستوديو_TYPE_تشيكينج": "dvclive.studio.TYPE_CHECKING",
    "دفكليف_فابريك_DVC_ليف_لوجير_لوجير_JOIN_CHAR": "dvclive.fabric.DVCLiveLogger.LOGGER_JOIN_CHAR",
    "دفكليف_فابريك_TYPE_تشيكينج": "dvclive.fabric.TYPE_CHECKING",
    "دفكليف_ليف_BLANK_نوتيبوك_ريبورت": "dvclive.live.BLANK_NOTEBOOK_REPORT",
    "دفكليف_ليف_NULL_SHA": "dvclive.live.NULL_SHA",
    "دفكليف_ليف_TYPE_تشيكينج": "dvclive.live.TYPE_CHECKING",
    "دفكليف_مونيتور_سيستيم_GPU_افيلابل": "dvclive.monitor_system.GPU_AVAILABLE",
    "دفكليف_مونيتور_سيستيم_جيجابيتيس_ديفيدير": "dvclive.monitor_system.GIGABYTES_DIVIDER",
    "دفكليف_مونيتور_سيستيم_متري_CPU_COUNT": "dvclive.monitor_system.METRIC_CPU_COUNT",
    "دفكليف_مونيتور_سيستيم_متري_CPU_USAGE_بيرسينت": "dvclive.monitor_system.METRIC_CPU_USAGE_PERCENT",
    "دفكليف_مونيتور_سيستيم_متري_CPU_باراليليزاتيون_بيرسينت": "dvclive.monitor_system.METRIC_CPU_PARALLELIZATION_PERCENT",
    "دفكليف_مونيتور_سيستيم_متري_DISK_TOTAL_GB": "dvclive.monitor_system.METRIC_DISK_TOTAL_GB",
    "دفكليف_مونيتور_سيستيم_متري_DISK_USAGE_GB": "dvclive.monitor_system.METRIC_DISK_USAGE_GB",
    "دفكليف_مونيتور_سيستيم_متري_DISK_USAGE_بيرسينت": "dvclive.monitor_system.METRIC_DISK_USAGE_PERCENT",
    "دفكليف_مونيتور_سيستيم_متري_GPU_COUNT": "dvclive.monitor_system.METRIC_GPU_COUNT",
    "دفكليف_مونيتور_سيستيم_متري_GPU_USAGE_بيرسينت": "dvclive.monitor_system.METRIC_GPU_USAGE_PERCENT",
    "دفكليف_مونيتور_سيستيم_متري_RAM_TOTAL_GB": "dvclive.monitor_system.METRIC_RAM_TOTAL_GB",
    "دفكليف_مونيتور_سيستيم_متري_RAM_USAGE_GB": "dvclive.monitor_system.METRIC_RAM_USAGE_GB",
    "دفكليف_مونيتور_سيستيم_متري_RAM_USAGE_بيرسينت": "dvclive.monitor_system.METRIC_RAM_USAGE_PERCENT",
    "دفكليف_مونيتور_سيستيم_متري_VRAM_TOTAL_GB": "dvclive.monitor_system.METRIC_VRAM_TOTAL_GB",
    "دفكليف_مونيتور_سيستيم_متري_VRAM_USAGE_GB": "dvclive.monitor_system.METRIC_VRAM_USAGE_GB",
    "دفكليف_مونيتور_سيستيم_متري_VRAM_USAGE_بيرسينت": "dvclive.monitor_system.METRIC_VRAM_USAGE_PERCENT",
    "دفكليف_مونيتور_سيستيم_مينيموم_CPU_USAGE_TO_BE_اكتيف": "dvclive.monitor_system.MINIMUM_CPU_USAGE_TO_BE_ACTIVE",
    "دفكليف_وتيلس_TYPE_تشيكينج": "dvclive.utils.TYPE_CHECKING",
    "دفكليف_ينف_DVC_EXP_NAME": "dvclive.env.DVC_EXP_NAME",
    "دفكليف_ينف_DVC_EXP_باسيلين_REV": "dvclive.env.DVC_EXP_BASELINE_REV",
    "دفكليف_ينف_DVC_ROOT": "dvclive.env.DVC_ROOT",
    "دفكليف_ينف_دفكليف_OPEN": "dvclive.env.DVCLIVE_OPEN",
    "دفكليف_ينف_دفكليف_TEST": "dvclive.env.DVCLIVE_TEST",
    "دفكليف_ينف_دفكليف_ريسوم": "dvclive.env.DVCLIVE_RESUME",
    "دفكليف_ينف_دفكليف_لوجليفيل": "dvclive.env.DVCLIVE_LOGLEVEL",
}

IMPORT_MODULES = ['dvclive', 'dvclive.dvc', 'dvclive.env', 'dvclive.error', 'dvclive.fabric', 'dvclive.huggingface', 'dvclive.lgbm', 'dvclive.lightning', 'dvclive.live', 'dvclive.monitor_system', 'dvclive.optuna', 'dvclive.plots.base', 'dvclive.plots.custom', 'dvclive.plots.image', 'dvclive.plots.metric', 'dvclive.plots.sklearn', 'dvclive.plots.utils', 'dvclive.report', 'dvclive.serialize', 'dvclive.studio', 'dvclive.utils', 'dvclive.vscode']
IMPORT_CHECK = r"(?<![\w.])(?:dvclive)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DVCLIVE_HELP = [
    "# dvclive - مكتبة dvclive للغة APL",
]

_DVCLIVE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dvclive_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DVCLIVE_CONSTS:
        return DVCLIVE_CONSTS[word]
    if word in DVCLIVE_FUNCS:
        return DVCLIVE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DVCLIVE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DVCLIVE_TOKEN.sub(_dvclive_replace, text)
