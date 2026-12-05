"""مولّد تلقائياً — مكتبة aplr لـ APL.

مكتبة aplr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aplr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APLR_FUNCS = {
    "ابلر_ابلر_APLR_تونير": "aplr.aplr.APLRTuner",
    "ابلر_ابلر_APLR_تونير_بريديكت": "aplr.aplr.APLRTuner.predict",
    "ابلر_ابلر_APLR_تونير_بريديكت_بروبا": "aplr.aplr.APLRTuner.predict_proba",
    "ابلر_ابلر_APLR_تونير_بريديكت_كلاس_بروبابيليتيس": "aplr.aplr.APLRTuner.predict_class_probabilities",
    "ابلر_ابلر_APLR_تونير_جلب_بيست_يستيماتور": "aplr.aplr.APLRTuner.get_best_estimator",
    "ابلر_ابلر_APLR_تونير_جلب_كف_ريسولتس": "aplr.aplr.APLRTuner.get_cv_results",
    "ابلر_ابلر_APLR_تونير_فيت": "aplr.aplr.APLRTuner.fit",
    "ابلر_ابلر_APLR_ريجريسور": "aplr.aplr.APLRRegressor",
    "ابلر_ابلر_APLR_ريجريسور_احذف_بروفيديد_كوستوم_فونكتيونس": "aplr.aplr.APLRRegressor.remove_provided_custom_functions",
    "ابلر_ابلر_APLR_ريجريسور_امسح_كف_ريسولتس": "aplr.aplr.APLRRegressor.clear_cv_results",
    "ابلر_ابلر_APLR_ريجريسور_بريديكت": "aplr.aplr.APLRRegressor.predict",
    "ابلر_ابلر_APLR_ريجريسور_بلوت_افيلياتيون_شاب": "aplr.aplr.APLRRegressor.plot_affiliation_shape",
    "ابلر_ابلر_APLR_ريجريسور_جلب_أساس_بريديكتورس_ين_يتش_فريد_تيرم_افيلياتيون": "aplr.aplr.APLRRegressor.get_base_predictors_in_each_unique_term_affiliation",
    "ابلر_ابلر_APLR_ريجريسور_جلب_بارامس": "aplr.aplr.APLRRegressor.get_params",
    "ابلر_ابلر_APLR_ريجريسور_جلب_تيرم_افيلياتيونس": "aplr.aplr.APLRRegressor.get_term_affiliations",
    "ابلر_ابلر_APLR_ريجريسور_جلب_تيرم_كويفيسينتس": "aplr.aplr.APLRRegressor.get_term_coefficients",
    "ابلر_ابلر_APLR_ريجريسور_جلب_تيرم_مين_بريديكتور_ينديكسيس": "aplr.aplr.APLRRegressor.get_term_main_predictor_indexes",
    "ابلر_ابلر_APLR_ريجريسور_جلب_تيرم_ناميس": "aplr.aplr.APLRRegressor.get_term_names",
    "ابلر_ابلر_APLR_ريجريسور_جلب_تيرم_يمبورتانك": "aplr.aplr.APLRRegressor.get_term_importance",
    "ابلر_ابلر_APLR_ريجريسور_جلب_تيرم_ينتيراكتيون_ليفيلس": "aplr.aplr.APLRRegressor.get_term_interaction_levels",
    "ابلر_ابلر_APLR_ريجريسور_جلب_فاليداتيون_تونينج_متري": "aplr.aplr.APLRRegressor.get_validation_tuning_metric",
    "ابلر_ابلر_APLR_ريجريسور_جلب_فاليداتيون_خطأ_ستيبس": "aplr.aplr.APLRRegressor.get_validation_error_steps",
    "ابلر_ابلر_APLR_ريجريسور_جلب_فريد_تيرم_افيلياتيون_شاب": "aplr.aplr.APLRRegressor.get_unique_term_affiliation_shape",
    "ابلر_ابلر_APLR_ريجريسور_جلب_فريد_تيرم_افيلياتيونس": "aplr.aplr.APLRRegressor.get_unique_term_affiliations",
    "ابلر_ابلر_APLR_ريجريسور_جلب_فيتور_يمبورتانك": "aplr.aplr.APLRRegressor.get_feature_importance",
    "ابلر_ابلر_APLR_ريجريسور_جلب_كف_خطأ": "aplr.aplr.APLRRegressor.get_cv_error",
    "ابلر_ابلر_APLR_ريجريسور_جلب_كف_عينة_ويغت": "aplr.aplr.APLRRegressor.get_cv_sample_weight",
    "ابلر_ابلر_APLR_ريجريسور_جلب_كف_فاليداتيون_بريديكتيونس": "aplr.aplr.APLRRegressor.get_cv_validation_predictions",
    "ابلر_ابلر_APLR_ريجريسور_جلب_كف_فاليداتيون_ينديكسيس": "aplr.aplr.APLRRegressor.get_cv_validation_indexes",
    "ابلر_ابلر_APLR_ريجريسور_جلب_كف_ي": "aplr.aplr.APLRRegressor.get_cv_y",
    "ابلر_ابلر_APLR_ريجريسور_جلب_مين_يفيكت_شاب": "aplr.aplr.APLRRegressor.get_main_effect_shape",
    "ابلر_ابلر_APLR_ريجريسور_جلب_نوم_كف_فولدس": "aplr.aplr.APLRRegressor.get_num_cv_folds",
    "ابلر_ابلر_APLR_ريجريسور_جلب_وبتيمال_م": "aplr.aplr.APLRRegressor.get_optimal_m",
    "ابلر_ابلر_APLR_ريجريسور_جلب_ينتيرسيبت": "aplr.aplr.APLRRegressor.get_intercept",
    "ابلر_ابلر_APLR_ريجريسور_ضبط_بارامس": "aplr.aplr.APLRRegressor.set_params",
    "ابلر_ابلر_APLR_ريجريسور_ضبط_بريديكت_ريكويست": "aplr.aplr.APLRRegressor.set_predict_request",
    "ابلر_ابلر_APLR_ريجريسور_ضبط_تيرم_ناميس": "aplr.aplr.APLRRegressor.set_term_names",
    "ابلر_ابلر_APLR_ريجريسور_ضبط_سكور_ريكويست": "aplr.aplr.APLRRegressor.set_score_request",
    "ابلر_ابلر_APLR_ريجريسور_ضبط_فيت_ريكويست": "aplr.aplr.APLRRegressor.set_fit_request",
    "ابلر_ابلر_APLR_ريجريسور_ضبط_ينتيرسيبت": "aplr.aplr.APLRRegressor.set_intercept",
    "ابلر_ابلر_APLR_ريجريسور_فيت": "aplr.aplr.APLRRegressor.fit",
    "ابلر_ابلر_APLR_ريجريسور_كالكولات_تيرم_يمبورتانك": "aplr.aplr.APLRRegressor.calculate_term_importance",
    "ابلر_ابلر_APLR_ريجريسور_كالكولات_تيرمس": "aplr.aplr.APLRRegressor.calculate_terms",
    "ابلر_ابلر_APLR_ريجريسور_كالكولات_فيتور_يمبورتانك": "aplr.aplr.APLRRegressor.calculate_feature_importance",
    "ابلر_ابلر_APLR_ريجريسور_كالكولات_لوكال_تيرم_كونتريبوتيون": "aplr.aplr.APLRRegressor.calculate_local_term_contribution",
    "ابلر_ابلر_APLR_ريجريسور_كالكولات_لوكال_فيتور_كونتريبوتيون": "aplr.aplr.APLRRegressor.calculate_local_feature_contribution",
    "ابلر_ابلر_APLR_ريجريسور_كالكولات_لوكال_كونتريبوتيون_فروم_سيليكتيد_تيرمس": "aplr.aplr.APLRRegressor.calculate_local_contribution_from_selected_terms",
    "ابلر_ابلر_APLR_كلاسيفير": "aplr.aplr.APLRClassifier",
    "ابلر_ابلر_APLR_كلاسيفير_امسح_كف_ريسولتس": "aplr.aplr.APLRClassifier.clear_cv_results",
    "ابلر_ابلر_APLR_كلاسيفير_بريديكت": "aplr.aplr.APLRClassifier.predict",
    "ابلر_ابلر_APLR_كلاسيفير_بريديكت_بروبا": "aplr.aplr.APLRClassifier.predict_proba",
    "ابلر_ابلر_APLR_كلاسيفير_بريديكت_كلاس_بروبابيليتيس": "aplr.aplr.APLRClassifier.predict_class_probabilities",
    "ابلر_ابلر_APLR_كلاسيفير_جلب_أساس_بريديكتورس_ين_يتش_فريد_تيرم_افيلياتيون": "aplr.aplr.APLRClassifier.get_base_predictors_in_each_unique_term_affiliation",
    "ابلر_ابلر_APLR_كلاسيفير_جلب_بارامس": "aplr.aplr.APLRClassifier.get_params",
    "ابلر_ابلر_APLR_كلاسيفير_جلب_فاليداتيون_خطأ_ستيبس": "aplr.aplr.APLRClassifier.get_validation_error_steps",
    "ابلر_ابلر_APLR_كلاسيفير_جلب_فريد_تيرم_افيلياتيونس": "aplr.aplr.APLRClassifier.get_unique_term_affiliations",
    "ابلر_ابلر_APLR_كلاسيفير_جلب_فيتور_يمبورتانك": "aplr.aplr.APLRClassifier.get_feature_importance",
    "ابلر_ابلر_APLR_كلاسيفير_جلب_كاتيجوريس": "aplr.aplr.APLRClassifier.get_categories",
    "ابلر_ابلر_APLR_كلاسيفير_جلب_كف_خطأ": "aplr.aplr.APLRClassifier.get_cv_error",
    "ابلر_ابلر_APLR_كلاسيفير_جلب_لوجيت_موديل": "aplr.aplr.APLRClassifier.get_logit_model",
    "ابلر_ابلر_APLR_كلاسيفير_ضبط_بارامس": "aplr.aplr.APLRClassifier.set_params",
    "ابلر_ابلر_APLR_كلاسيفير_ضبط_بريديكت_ريكويست": "aplr.aplr.APLRClassifier.set_predict_request",
    "ابلر_ابلر_APLR_كلاسيفير_ضبط_سكور_ريكويست": "aplr.aplr.APLRClassifier.set_score_request",
    "ابلر_ابلر_APLR_كلاسيفير_ضبط_فيت_ريكويست": "aplr.aplr.APLRClassifier.set_fit_request",
    "ابلر_ابلر_APLR_كلاسيفير_فيت": "aplr.aplr.APLRClassifier.fit",
    "ابلر_ابلر_APLR_كلاسيفير_كالكولات_لوكال_فيتور_كونتريبوتيون": "aplr.aplr.APLRClassifier.calculate_local_feature_contribution",
}

APLR_CONSTS = {
}

IMPORT_MODULES = ['aplr', 'aplr.aplr']
IMPORT_CHECK = r"(?<![\w.])(?:aplr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APLR_HELP = [
    "# aplr - مكتبة aplr للغة APL",
]

_APLR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aplr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APLR_CONSTS:
        return APLR_CONSTS[word]
    if word in APLR_FUNCS:
        return APLR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APLR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APLR_TOKEN.sub(_aplr_replace, text)
