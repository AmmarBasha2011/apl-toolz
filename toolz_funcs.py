"""مولّد تلقائياً — مكتبة toolz لـ APL.

أدوات البرمجة الوظيفية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية toolz، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOOLZ_FUNCS = {
    "تولز_ديكتولز_اسوك": "toolz.dicttoolz.assoc",
    "تولز_ديكتولز_اسوك_ين": "toolz.dicttoolz.assoc_in",
    "تولز_ديكتولز_جلب_ين": "toolz.dicttoolz.get_in",
    "تولز_ديكتولز_حدّث_ين": "toolz.dicttoolz.update_in",
    "تولز_ديكتولز_ديسوك": "toolz.dicttoolz.dissoc",
    "تولز_ديكتولز_فالفيلتير": "toolz.dicttoolz.valfilter",
    "تولز_ديكتولز_فالماب": "toolz.dicttoolz.valmap",
    "تولز_ديكتولز_كيفيلتير": "toolz.dicttoolz.keyfilter",
    "تولز_ديكتولز_كيماب": "toolz.dicttoolz.keymap",
    "تولز_ديكتولز_ميرج": "toolz.dicttoolz.merge",
    "تولز_ديكتولز_ميرج_ويث": "toolz.dicttoolz.merge_with",
    "تولز_ديكتولز_يتيماب": "toolz.dicttoolz.itemmap",
    "تولز_ديكتولز_يتيمفيلتير": "toolz.dicttoolz.itemfilter",
    "تولز_ريسيبيس_بارتيتيونبي": "toolz.recipes.partitionby",
    "تولز_ريسيبيس_كاونتبي": "toolz.recipes.countby",
    "تولز_ساندبوكس_باراليل_فولد": "toolz.sandbox.parallel.fold",
    "تولز_ساندبوكس_كور_فك_الضم": "toolz.sandbox.core.unzip",
    "تولز_ساندبوكس_كور_يكواليتي_هاش_مفتاح": "toolz.sandbox.core.EqualityHashKey",
    "تولز_فونكتولز_ابلي": "toolz.functoolz.apply",
    "تولز_فونكتولز_بيب": "toolz.functoolz.pipe",
    "تولز_فونكتولز_ثريد_آخر": "toolz.functoolz.thread_last",
    "تولز_فونكتولز_ثريد_أول": "toolz.functoolz.thread_first",
    "تولز_فونكتولز_جوكست": "toolz.functoolz.juxt",
    "تولز_فونكتولز_دو": "toolz.functoolz.do",
    "تولز_فونكتولز_ريتورن_لاشيء": "toolz.functoolz.return_none",
    "تولز_فونكتولز_كوري": "toolz.functoolz.curry",
    "تولز_فونكتولز_كوري_استدعاء": "toolz.functoolz.curry.call",
    "تولز_فونكتولز_كوري_بيند": "toolz.functoolz.curry.bind",
    "تولز_فونكتولز_كومبليمينت": "toolz.functoolz.complement",
    "تولز_فونكتولز_كومبوس": "toolz.functoolz.Compose",
    "تولز_فونكتولز_كومبوس_2": "toolz.functoolz.compose",
    "تولز_فونكتولز_كومبوس_يسار": "toolz.functoolz.compose_left",
    "تولز_فونكتولز_نوم_ريكويريد_ارجس": "toolz.functoolz.num_required_args",
    "تولز_فونكتولز_هل_اريتي": "toolz.functoolz.is_arity",
    "تولز_فونكتولز_هل_بارتيال_ارجس": "toolz.functoolz.is_partial_args",
    "تولز_فونكتولز_هل_فاليد_ارجس": "toolz.functoolz.is_valid_args",
    "تولز_فونكتولز_يدينتيتي": "toolz.functoolz.identity",
    "تولز_فونكتولز_يكسيبتس": "toolz.functoolz.excepts",
    "تولز_فونكتولز_يملك_فارارجس": "toolz.functoolz.has_varargs",
    "تولز_فونكتولز_يملك_كيوردس": "toolz.functoolz.has_keywords",
    "تولز_فونكتولز_ينستانسيبروبيرتي": "toolz.functoolz.instanceproperty",
    "تولز_فونكتولز_ينستانك_بروبيرتي": "toolz.functoolz.InstanceProperty",
    "تولز_وتيلس_ريسيس": "toolz.utils.raises",
    "تولز_يتيرتولز_آخر": "toolz.itertoolz.last",
    "تولز_يتيرتولز_أسقط": "toolz.itertoolz.drop",
    "تولز_يتيرتولز_أول": "toolz.itertoolz.first",
    "تولز_يتيرتولز_احذف": "toolz.itertoolz.remove",
    "تولز_يتيرتولز_اربط": "toolz.itertoolz.join",
    "تولز_يتيرتولز_اطّلع": "toolz.itertoolz.peek",
    "تولز_يتيرتولز_الترتيب": "toolz.itertoolz.nth",
    "تولز_يتيرتولز_بلوك": "toolz.itertoolz.pluck",
    "تولز_يتيرتولز_بيكن": "toolz.itertoolz.peekn",
    "تولز_يتيرتولز_تشابك": "toolz.itertoolz.interleave",
    "تولز_يتيرتولز_توبك": "toolz.itertoolz.topk",
    "تولز_يتيرتولز_ثانية": "toolz.itertoolz.second",
    "تولز_يتيرتولز_جراوبي": "toolz.itertoolz.groupby",
    "تولز_يتيرتولز_جلب": "toolz.itertoolz.get",
    "تولز_يتيرتولز_جيتير": "toolz.itertoolz.getter",
    "تولز_يتيرتولز_خذ": "toolz.itertoolz.take",
    "تولز_يتيرتولز_خذ_الترتيب": "toolz.itertoolz.take_nth",
    "تولز_يتيرتولز_ديف": "toolz.itertoolz.diff",
    "تولز_يتيرتولز_ذيل": "toolz.itertoolz.tail",
    "تولز_يتيرتولز_راكم": "toolz.itertoolz.accumulate",
    "تولز_يتيرتولز_ريدوسيبي": "toolz.itertoolz.reduceby",
    "تولز_يتيرتولز_عدد": "toolz.itertoolz.count",
    "تولز_يتيرتولز_عشوائي_عينة": "toolz.itertoolz.random_sample",
    "تولز_يتيرتولز_فريد": "toolz.itertoolz.unique",
    "تولز_يتيرتولز_فريكوينسيس": "toolz.itertoolz.frequencies",
    "تولز_يتيرتولز_قسّم": "toolz.itertoolz.partition",
    "تولز_يتيرتولز_قسّم_كل": "toolz.itertoolz.partition_all",
    "تولز_يتيرتولز_كرر": "toolz.itertoolz.iterate",
    "تولز_يتيرتولز_كونس": "toolz.itertoolz.cons",
    "تولز_يتيرتولز_كونكات": "toolz.itertoolz.concat",
    "تولز_يتيرتولز_كونكاتف": "toolz.itertoolz.concatv",
    "تولز_يتيرتولز_مابكات": "toolz.itertoolz.mapcat",
    "تولز_يتيرتولز_منزلق_نافذة": "toolz.itertoolz.sliding_window",
    "تولز_يتيرتولز_ميرج_مرتب": "toolz.itertoolz.merge_sorted",
    "تولز_يتيرتولز_يسديستينكت": "toolz.itertoolz.isdistinct",
    "تولز_يتيرتولز_يسيتيرابل": "toolz.itertoolz.isiterable",
    "تولز_يتيرتولز_ينتيربوس": "toolz.itertoolz.interpose",
}

TOOLZ_CONSTS = {
    "تولز_فونكتولز_PYPY": "toolz.functoolz.PYPY",
    "تولز_كومباتيبيليتي_PY3": "toolz.compatibility.PY3",
    "تولز_كومباتيبيليتي_PY34": "toolz.compatibility.PY34",
    "تولز_كومباتيبيليتي_PYPY": "toolz.compatibility.PYPY",
}

IMPORT_MODULES = ['toolz', 'toolz.compatibility', 'toolz.dicttoolz', 'toolz.functoolz', 'toolz.itertoolz', 'toolz.recipes', 'toolz.sandbox.core', 'toolz.sandbox.parallel', 'toolz.utils']
IMPORT_CHECK = r"(?<![\w.])(?:toolz)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOOLZ_HELP = [
    "# toolz - أدوات البرمجة الوظيفية",
]

_TOOLZ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _toolz_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOOLZ_CONSTS:
        return TOOLZ_CONSTS[word]
    if word in TOOLZ_FUNCS:
        return TOOLZ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOOLZ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOOLZ_TOKEN.sub(_toolz_replace, text)
