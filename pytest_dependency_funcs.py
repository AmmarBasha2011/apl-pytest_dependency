"""مولّد تلقائياً — مكتبة pytest_dependency لـ APL.

مكتبة pytest_dependency للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_dependency، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_DEPENDENCY_FUNCS = {
    "بيتيست_ديبيندينسي_بيتيست_ادوبتيون": "pytest_dependency.pytest_addoption",
    "بيتيست_ديبيندينسي_بيتيست_رونتيست_سيتوب": "pytest_dependency.pytest_runtest_setup",
    "بيتيست_ديبيندينسي_بيتيست_رونتيست_ماكيريبورت": "pytest_dependency.pytest_runtest_makereport",
    "بيتيست_ديبيندينسي_بيتيست_كونفيجور": "pytest_dependency.pytest_configure",
    "بيتيست_ديبيندينسي_ديبيندس": "pytest_dependency.depends",
    "بيتيست_ديبيندينسي_ديبيندينسي_عنصر_ستاتوس": "pytest_dependency.DependencyItemStatus",
    "بيتيست_ديبيندينسي_ديبيندينسي_عنصر_ستاتوس_أضف_نتيجة": "pytest_dependency.DependencyItemStatus.addResult",
    "بيتيست_ديبيندينسي_ديبيندينسي_عنصر_ستاتوس_هل_سوكسيس": "pytest_dependency.DependencyItemStatus.isSuccess",
    "بيتيست_ديبيندينسي_ديبيندينسي_ماناجير": "pytest_dependency.DependencyManager",
    "بيتيست_ديبيندينسي_ديبيندينسي_ماناجير_أضف_نتيجة": "pytest_dependency.DependencyManager.addResult",
    "بيتيست_ديبيندينسي_ديبيندينسي_ماناجير_تشيك_ديبيند": "pytest_dependency.DependencyManager.checkDepend",
    "بيتيست_ديبيندينسي_ديبيندينسي_ماناجير_جلب_ماناجير": "pytest_dependency.DependencyManager.getManager",
}

PYTEST_DEPENDENCY_CONSTS = {
}

IMPORT_MODULES = ['pytest_dependency']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_dependency)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_DEPENDENCY_HELP = [
    "# pytest_dependency - مكتبة pytest_dependency للغة APL",
]

_PYTEST_DEPENDENCY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_dependency_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_DEPENDENCY_CONSTS:
        return PYTEST_DEPENDENCY_CONSTS[word]
    if word in PYTEST_DEPENDENCY_FUNCS:
        return PYTEST_DEPENDENCY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_DEPENDENCY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_DEPENDENCY_TOKEN.sub(_pytest_dependency_replace, text)
