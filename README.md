Last updated: 2026-12-06

# مكتبة dvclive للغة APL

مكتبة dvclive للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dvclive`.

## التثبيت

```
عمار مكتبة تحميل dvclive
```

أو من داخل مشروعك:

```apl
استورد dvclive
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dvclive`، فلازم تكون متسطبة:

```
pip install dvclive
```

## الكلمات اللي بتضيفها

**144 عنصراً عربياً** (الدوال: 110، الثوابت: 34).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دفكليف_بلوتس_أساس_بيانات` | `dvclive.plots.base.Data` | دالة |
| `دفكليف_بلوتس_أساس_بيانات_فرّغ` | `dvclive.plots.base.Data.dump` | دالة |
| `دفكليف_بلوتس_أساس_بيانات_كاولد_سجل` | `dvclive.plots.base.Data.could_log` | دالة |
| `دفكليف_بلوتس_سكليرن_SK_ليرن_بلوت` | `dvclive.plots.sklearn.SKLearnPlot` | دالة |
| `دفكليف_بلوتس_سكليرن_SK_ليرن_بلوت_كاولد_سجل` | `dvclive.plots.sklearn.SKLearnPlot.could_log` | دالة |
| `دفكليف_بلوتس_سكليرن_بريسيسيون_ريكال` | `dvclive.plots.sklearn.PrecisionRecall` | دالة |
| `دفكليف_بلوتس_سكليرن_بريسيسيون_ريكال_فرّغ` | `dvclive.plots.sklearn.PrecisionRecall.dump` | دالة |
| `دفكليف_بلوتس_سكليرن_ديت` | `dvclive.plots.sklearn.Det` | دالة |
| `دفكليف_بلوتس_سكليرن_ديت_فرّغ` | `dvclive.plots.sklearn.Det.dump` | دالة |
| `دفكليف_بلوتس_سكليرن_روك` | `dvclive.plots.sklearn.Roc` | دالة |
| `دفكليف_بلوتس_سكليرن_روك_فرّغ` | `dvclive.plots.sklearn.Roc.dump` | دالة |
| `دفكليف_بلوتس_سكليرن_كاليبراتيون` | `dvclive.plots.sklearn.Calibration` | دالة |
| `دفكليف_بلوتس_سكليرن_كاليبراتيون_فرّغ` | `dvclive.plots.sklearn.Calibration.dump` | دالة |
| `دفكليف_بلوتس_سكليرن_كونفوسيون_ماتريكس` | `dvclive.plots.sklearn.ConfusionMatrix` | دالة |
| `دفكليف_بلوتس_سكليرن_كونفوسيون_ماتريكس_فرّغ` | `dvclive.plots.sklearn.ConfusionMatrix.dump` | دالة |
| `دفكليف_بلوتس_كوستوم_كوستوم_بلوت` | `dvclive.plots.custom.CustomPlot` | دالة |
| `دفكليف_بلوتس_كوستوم_كوستوم_بلوت_فرّغ` | `dvclive.plots.custom.CustomPlot.dump` | دالة |
| `دفكليف_بلوتس_كوستوم_كوستوم_بلوت_كاولد_سجل` | `dvclive.plots.custom.CustomPlot.could_log` | دالة |
| `دفكليف_بلوتس_متري_متري` | `dvclive.plots.metric.Metric` | دالة |
| `دفكليف_بلوتس_متري_متري_فرّغ` | `dvclive.plots.metric.Metric.dump` | دالة |
| `دفكليف_بلوتس_متري_متري_كاولد_سجل` | `dvclive.plots.metric.Metric.could_log` | دالة |
| `دفكليف_بلوتس_وتيلس_نومبي_ينكودير` | `dvclive.plots.utils.NumpyEncoder` | دالة |
| `دفكليف_بلوتس_وتيلس_نومبي_ينكودير_افتراضي` | `dvclive.plots.utils.NumpyEncoder.default` | دالة |
| `دفكليف_بلوتس_يماج_يماج` | `dvclive.plots.image.Image` | دالة |
| `دفكليف_بلوتس_يماج_يماج_فرّغ` | `dvclive.plots.image.Image.dump` | دالة |
| `دفكليف_بلوتس_يماج_يماج_كاولد_سجل` | `dvclive.plots.image.Image.could_log` | دالة |
| `دفكليف_خطأ_دفك_ليف_خطأ` | `dvclive.error.DvcLiveError` | دالة |
| `دفكليف_خطأ_ينفاليد_باراميتير_نوع_خطأ` | `dvclive.error.InvalidParameterTypeError` | دالة |
| `دفكليف_خطأ_ينفاليد_بلوت_نوع_خطأ` | `dvclive.error.InvalidPlotTypeError` | دالة |
| `دفكليف_خطأ_ينفاليد_بيانات_نوع_خطأ` | `dvclive.error.InvalidDataTypeError` | دالة |
| `دفكليف_خطأ_ينفاليد_دفسيامل_خطأ` | `dvclive.error.InvalidDvcyamlError` | دالة |
| `دفكليف_خطأ_ينفاليد_ريبورت_نمط_خطأ` | `dvclive.error.InvalidReportModeError` | دالة |
| `دفكليف_خطأ_ينفاليد_يماج_اسم_خطأ` | `dvclive.error.InvalidImageNameError` | دالة |
| `دفكليف_دفك_جد_وفيرلابينج_ستاج` | `dvclive.dvc.find_overlapping_stage` | دالة |
| `دفكليف_دفك_جلب_دفك_ريبو` | `dvclive.dvc.get_dvc_repo` | دالة |
| `دفكليف_دفك_جلب_يكسب_اسم` | `dvclive.dvc.get_exp_name` | دالة |
| `دفكليف_دفك_حدّث_دفسيامل` | `dvclive.dvc.update_dvcyaml` | دالة |
| `دفكليف_دفك_ماك_دفسيامل` | `dvclive.dvc.make_dvcyaml` | دالة |
| `دفكليف_دفك_ينسور_دير_هل_تراكيد` | `dvclive.dvc.ensure_dir_is_tracked` | دالة |
| `دفكليف_ريبورت_جلب_بارامس_رينديريرس` | `dvclive.report.get_params_renderers` | دالة |
| `دفكليف_ريبورت_جلب_سكالار_رينديريرس` | `dvclive.report.get_scalar_renderers` | دالة |
| `دفكليف_ريبورت_جلب_سكليرن_بلوت_رينديريرس` | `dvclive.report.get_sklearn_plot_renderers` | دالة |
| `دفكليف_ريبورت_جلب_كوستوم_بلوت_رينديريرس` | `dvclive.report.get_custom_plot_renderers` | دالة |
| `دفكليف_ريبورت_جلب_ميتريكس_رينديريرس` | `dvclive.report.get_metrics_renderers` | دالة |
| `دفكليف_ريبورت_جلب_يماج_رينديريرس` | `dvclive.report.get_image_renderers` | دالة |
| `دفكليف_ريبورت_ماك_ريبورت` | `dvclive.report.make_report` | دالة |
| `دفكليف_ستوديو_جلب_دفك_ستوديو_إعداد` | `dvclive.studio.get_dvc_studio_config` | دالة |
| `دفكليف_ستوديو_ينكريمينت_نوم_بوينتس_سينت_إلى_ستوديو` | `dvclive.studio.increment_num_points_sent_to_studio` | دالة |
| `دفكليف_سيرياليز_YAML_خطأ` | `dvclive.serialize.YAMLError` | دالة |
| `دفكليف_سيرياليز_YAML_ملف_كوروبتيد_خطأ` | `dvclive.serialize.YAMLFileCorruptedError` | دالة |
| `دفكليف_سيرياليز_جلب_يامل` | `dvclive.serialize.get_yaml` | دالة |
| `دفكليف_سيرياليز_حمّل_يامل` | `dvclive.serialize.load_yaml` | دالة |
| `دفكليف_سيرياليز_فرّغ_جسون` | `dvclive.serialize.dump_json` | دالة |
| `دفكليف_سيرياليز_فرّغ_يامل` | `dvclive.serialize.dump_yaml` | دالة |
| `دفكليف_سيرياليز_ماك_دير` | `dvclive.serialize.make_dir` | دالة |
| `دفكليف_فابريك_DVC_ليف_لوجير` | `dvclive.fabric.DVCLiveLogger` | دالة |
| `دفكليف_فابريك_DVC_ليف_لوجير_سجل_ميتريكس` | `dvclive.fabric.DVCLiveLogger.log_metrics` | دالة |
| `دفكليف_فابريك_DVC_ليف_لوجير_سجل_هيبيربارامس` | `dvclive.fabric.DVCLiveLogger.log_hyperparams` | دالة |
| `دفكليف_فابريك_DVC_ليف_لوجير_فيناليز` | `dvclive.fabric.DVCLiveLogger.finalize` | دالة |
| `دفكليف_فسكود_كلينوب_دفكليف_ستيب_كومبليتيد` | `dvclive.vscode.cleanup_dvclive_step_completed` | دالة |
| `دفكليف_فسكود_مارك_دفكليف_ستيب_كومبليتيد` | `dvclive.vscode.mark_dvclive_step_completed` | دالة |
| `دفكليف_فسكود_مارك_دفكليف_فقط_ستارتيد` | `dvclive.vscode.mark_dvclive_only_started` | دالة |
| `دفكليف_فسكود_مارك_دفكليف_فقط_ينديد` | `dvclive.vscode.mark_dvclive_only_ended` | دالة |
| `دفكليف_لجبم_DVC_ليف_رد_نداء` | `dvclive.lgbm.DVCLiveCallback` | دالة |
| `دفكليف_ليغتنينج_DVC_ليف_لوجير` | `dvclive.lightning.DVCLiveLogger` | دالة |
| `دفكليف_ليغتنينج_DVC_ليف_لوجير_بعد_ساف_تشيكبوينت` | `dvclive.lightning.DVCLiveLogger.after_save_checkpoint` | دالة |
| `دفكليف_ليغتنينج_DVC_ليف_لوجير_سجل_ميتريكس` | `dvclive.lightning.DVCLiveLogger.log_metrics` | دالة |
| `دفكليف_ليغتنينج_DVC_ليف_لوجير_فيناليز` | `dvclive.lightning.DVCLiveLogger.finalize` | دالة |
| `دفكليف_ليف_ليف` | `dvclive.live.Live` | دالة |
| `دفكليف_ليف_ليف_اقرأ_ستيب` | `dvclive.live.Live.read_step` | دالة |
| `دفكليف_ليف_ليف_اقرأ_لاتيست` | `dvclive.live.Live.read_latest` | دالة |
| `دفكليف_ليف_ليف_التالي_ستيب` | `dvclive.live.Live.next_step` | دالة |
| `دفكليف_ليف_ليف_بوست_بيانات_إلى_ستوديو` | `dvclive.live.Live.post_data_to_studio` | دالة |
| `دفكليف_ليف_ليف_تزامن` | `dvclive.live.Live.sync` | دالة |
| `دفكليف_ليف_ليف_ذاكرة_مؤقتة` | `dvclive.live.Live.cache` | دالة |
| `دفكليف_ليف_ليف_ساف_دفك_يكسب` | `dvclive.live.Live.save_dvc_exp` | دالة |
| `دفكليف_ليف_ليف_سجل_ارتيفاكت` | `dvclive.live.Live.log_artifact` | دالة |
| `دفكليف_ليف_ليف_سجل_بارام` | `dvclive.live.Live.log_param` | دالة |
| `دفكليف_ليف_ليف_سجل_بارامس` | `dvclive.live.Live.log_params` | دالة |
| `دفكليف_ليف_ليف_سجل_بلوت` | `dvclive.live.Live.log_plot` | دالة |
| `دفكليف_ليف_ليف_سجل_سكليرن_بلوت` | `dvclive.live.Live.log_sklearn_plot` | دالة |
| `دفكليف_ليف_ليف_سجل_متري` | `dvclive.live.Live.log_metric` | دالة |
| `دفكليف_ليف_ليف_سجل_يماج` | `dvclive.live.Live.log_image` | دالة |
| `دفكليف_ليف_ليف_ماك_دفسيامل` | `dvclive.live.Live.make_dvcyaml` | دالة |
| `دفكليف_ليف_ليف_ماك_ريبورت` | `dvclive.live.Live.make_report` | دالة |
| `دفكليف_ليف_ليف_ماك_سوماري` | `dvclive.live.Live.make_summary` | دالة |
| `دفكليف_ليف_ليف_مونيتور_سيستيم` | `dvclive.live.Live.monitor_system` | دالة |
| `دفكليف_ليف_ليف_نهاية` | `dvclive.live.Live.end` | دالة |
| `دفكليف_هوجينجفاك_DVC_ليف_رد_نداء` | `dvclive.huggingface.DVCLiveCallback` | دالة |
| `دفكليف_هوجينجفاك_DVC_ليف_رد_نداء_عند_ترين_بداية` | `dvclive.huggingface.DVCLiveCallback.on_train_begin` | دالة |
| `دفكليف_هوجينجفاك_DVC_ليف_رد_نداء_عند_ترين_نهاية` | `dvclive.huggingface.DVCLiveCallback.on_train_end` | دالة |
| `دفكليف_هوجينجفاك_DVC_ليف_رد_نداء_عند_ساف` | `dvclive.huggingface.DVCLiveCallback.on_save` | دالة |
| `دفكليف_هوجينجفاك_DVC_ليف_رد_نداء_عند_سجل` | `dvclive.huggingface.DVCLiveCallback.on_log` | دالة |
| `دفكليف_وبتونا_DVC_ليف_رد_نداء` | `dvclive.optuna.DVCLiveCallback` | دالة |
| `دفكليف_وتيلس_اقرأ_لاتيست` | `dvclive.utils.read_latest` | دالة |
| `دفكليف_وتيلس_اقرأ_هيستوري` | `dvclive.utils.read_history` | دالة |
| `دفكليف_وتيلس_بارس_تسف` | `dvclive.utils.parse_tsv` | دالة |
| `دفكليف_وتيلس_بارس_جسون` | `dvclive.utils.parse_json` | دالة |
| `دفكليف_وتيلس_بارس_ميتريكس` | `dvclive.utils.parse_metrics` | دالة |
| `دفكليف_وتيلس_ريل_مسار` | `dvclive.utils.rel_path` | دالة |
| `دفكليف_وتيلس_ستاندارديز_متري_اسم` | `dvclive.utils.standardize_metric_name` | دالة |
| `دفكليف_وتيلس_شغّل_ونك` | `dvclive.utils.run_once` | دالة |
| `دفكليف_وتيلس_كاتش_اند_وارن` | `dvclive.utils.catch_and_warn` | دالة |
| `دفكليف_وتيلس_كلين_اند_انسخ_ينتو` | `dvclive.utils.clean_and_copy_into` | دالة |
| `دفكليف_وتيلس_كونفيرت_داتابوينتس_إلى_قائمة_من_ديكتس` | `dvclive.utils.convert_datapoints_to_list_of_dicts` | دالة |
| `دفكليف_وتيلس_ماتبلوتليب_ينستاليد` | `dvclive.utils.matplotlib_installed` | دالة |
| `دفكليف_وتيلس_يسينستانك_ويثاوت_يمبورت` | `dvclive.utils.isinstance_without_import` | دالة |
| `دفكليف_وتيلس_ينسيد_كولاب` | `dvclive.utils.inside_colab` | دالة |
| `دفكليف_وتيلس_ينسيد_نوتيبوك` | `dvclive.utils.inside_notebook` | دالة |
| `دفكليف_وتيلس_ينف_2_منطقي` | `dvclive.utils.env2bool` | دالة |
| `دفكليف_دفك_TYPE_تشيكينج` | `dvclive.dvc.TYPE_CHECKING` | ثابت |
| `دفكليف_ريبورت_BLANK_نوتيبوك_ريبورت` | `dvclive.report.BLANK_NOTEBOOK_REPORT` | ثابت |
| `دفكليف_ريبورت_TYPE_تشيكينج` | `dvclive.report.TYPE_CHECKING` | ثابت |
| `دفكليف_ستوديو_TYPE_تشيكينج` | `dvclive.studio.TYPE_CHECKING` | ثابت |
| `دفكليف_فابريك_DVC_ليف_لوجير_لوجير_JOIN_CHAR` | `dvclive.fabric.DVCLiveLogger.LOGGER_JOIN_CHAR` | ثابت |
| `دفكليف_فابريك_TYPE_تشيكينج` | `dvclive.fabric.TYPE_CHECKING` | ثابت |
| `دفكليف_ليف_BLANK_نوتيبوك_ريبورت` | `dvclive.live.BLANK_NOTEBOOK_REPORT` | ثابت |
| `دفكليف_ليف_NULL_SHA` | `dvclive.live.NULL_SHA` | ثابت |
| `دفكليف_ليف_TYPE_تشيكينج` | `dvclive.live.TYPE_CHECKING` | ثابت |
| `دفكليف_مونيتور_سيستيم_GPU_افيلابل` | `dvclive.monitor_system.GPU_AVAILABLE` | ثابت |
| `دفكليف_مونيتور_سيستيم_جيجابيتيس_ديفيدير` | `dvclive.monitor_system.GIGABYTES_DIVIDER` | ثابت |
| `دفكليف_مونيتور_سيستيم_متري_CPU_COUNT` | `dvclive.monitor_system.METRIC_CPU_COUNT` | ثابت |
| `دفكليف_مونيتور_سيستيم_متري_CPU_USAGE_بيرسينت` | `dvclive.monitor_system.METRIC_CPU_USAGE_PERCENT` | ثابت |
| `دفكليف_مونيتور_سيستيم_متري_CPU_باراليليزاتيون_بيرسينت` | `dvclive.monitor_system.METRIC_CPU_PARALLELIZATION_PERCENT` | ثابت |
| `دفكليف_مونيتور_سيستيم_متري_DISK_TOTAL_GB` | `dvclive.monitor_system.METRIC_DISK_TOTAL_GB` | ثابت |
| `دفكليف_مونيتور_سيستيم_متري_DISK_USAGE_GB` | `dvclive.monitor_system.METRIC_DISK_USAGE_GB` | ثابت |
| `دفكليف_مونيتور_سيستيم_متري_DISK_USAGE_بيرسينت` | `dvclive.monitor_system.METRIC_DISK_USAGE_PERCENT` | ثابت |
| `دفكليف_مونيتور_سيستيم_متري_GPU_COUNT` | `dvclive.monitor_system.METRIC_GPU_COUNT` | ثابت |
| `دفكليف_مونيتور_سيستيم_متري_GPU_USAGE_بيرسينت` | `dvclive.monitor_system.METRIC_GPU_USAGE_PERCENT` | ثابت |
| `دفكليف_مونيتور_سيستيم_متري_RAM_TOTAL_GB` | `dvclive.monitor_system.METRIC_RAM_TOTAL_GB` | ثابت |
| `دفكليف_مونيتور_سيستيم_متري_RAM_USAGE_GB` | `dvclive.monitor_system.METRIC_RAM_USAGE_GB` | ثابت |
| `دفكليف_مونيتور_سيستيم_متري_RAM_USAGE_بيرسينت` | `dvclive.monitor_system.METRIC_RAM_USAGE_PERCENT` | ثابت |
| `دفكليف_مونيتور_سيستيم_متري_VRAM_TOTAL_GB` | `dvclive.monitor_system.METRIC_VRAM_TOTAL_GB` | ثابت |
| `دفكليف_مونيتور_سيستيم_متري_VRAM_USAGE_GB` | `dvclive.monitor_system.METRIC_VRAM_USAGE_GB` | ثابت |
| `دفكليف_مونيتور_سيستيم_متري_VRAM_USAGE_بيرسينت` | `dvclive.monitor_system.METRIC_VRAM_USAGE_PERCENT` | ثابت |
| `دفكليف_مونيتور_سيستيم_مينيموم_CPU_USAGE_TO_BE_اكتيف` | `dvclive.monitor_system.MINIMUM_CPU_USAGE_TO_BE_ACTIVE` | ثابت |
| `دفكليف_وتيلس_TYPE_تشيكينج` | `dvclive.utils.TYPE_CHECKING` | ثابت |
| `دفكليف_ينف_DVC_EXP_NAME` | `dvclive.env.DVC_EXP_NAME` | ثابت |
| `دفكليف_ينف_DVC_EXP_باسيلين_REV` | `dvclive.env.DVC_EXP_BASELINE_REV` | ثابت |
| `دفكليف_ينف_DVC_ROOT` | `dvclive.env.DVC_ROOT` | ثابت |
| `دفكليف_ينف_دفكليف_OPEN` | `dvclive.env.DVCLIVE_OPEN` | ثابت |
| `دفكليف_ينف_دفكليف_TEST` | `dvclive.env.DVCLIVE_TEST` | ثابت |
| `دفكليف_ينف_دفكليف_ريسوم` | `dvclive.env.DVCLIVE_RESUME` | ثابت |
| `دفكليف_ينف_دفكليف_لوجليفيل` | `dvclive.env.DVCLIVE_LOGLEVEL` | ثابت |
