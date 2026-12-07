"""مولّد تلقائياً — مكتبة pytextrank لـ APL.

مكتبة pytextrank للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytextrank، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEXTRANK_FUNCS = {
    "بيتيكسترانك_أساس_أساس_نص_رانك": "pytextrank.base.BaseTextRank",
    "بيتيكسترانك_أساس_أساس_نص_رانك_اكتب_دوت": "pytextrank.base.BaseTextRank.write_dot",
    "بيتيكسترانك_أساس_أساس_نص_رانك_بلوت_كيفراسيس": "pytextrank.base.BaseTextRank.plot_keyphrases",
    "بيتيكسترانك_أساس_أساس_نص_رانك_جلب_بيرسوناليزاتيون": "pytextrank.base.BaseTextRank.get_personalization",
    "بيتيكسترانك_أساس_أساس_نص_رانك_جلب_ونيت_فيكتور": "pytextrank.base.BaseTextRank.get_unit_vector",
    "بيتيكسترانك_أساس_أساس_نص_رانك_ريسيت": "pytextrank.base.BaseTextRank.reset",
    "بيتيكسترانك_أساس_أساس_نص_رانك_سوماري": "pytextrank.base.BaseTextRank.summary",
    "بيتيكسترانك_أساس_أساس_نص_رانك_سيجمينت_باراجرافس": "pytextrank.base.BaseTextRank.segment_paragraphs",
    "بيتيكسترانك_أساس_أساس_نص_رانك_فاكتوري": "pytextrank.base.BaseTextRankFactory",
    "بيتيكسترانك_أساس_أساس_نص_رانك_كالك_تيكسترانك": "pytextrank.base.BaseTextRank.calc_textrank",
    "بيتيكسترانك_أساس_أساس_نص_رانك_كالك_سينت_ديست": "pytextrank.base.BaseTextRank.calc_sent_dist",
    "بيتيكسترانك_أساس_باراجراف": "pytextrank.base.Paragraph",
    "بيتيكسترانك_أساس_سينتينك": "pytextrank.base.Sentence",
    "بيتيكسترانك_أساس_سينتينك_نص": "pytextrank.base.Sentence.text",
    "بيتيكسترانك_أساس_سينتينك_يمبتي": "pytextrank.base.Sentence.empty",
    "بيتيكسترانك_أساس_فراس": "pytextrank.base.Phrase",
    "بيتيكسترانك_أساس_فيكتور_يليم": "pytextrank.base.VectorElem",
    "بيتيكسترانك_أساس_ليما": "pytextrank.base.Lemma",
    "بيتيكسترانك_أساس_ليما_لابيل": "pytextrank.base.Lemma.label",
    "بيتيكسترانك_بوسيتيونرانك_بوسيتيون_رانك": "pytextrank.positionrank.PositionRank",
    "بيتيكسترانك_بوسيتيونرانك_بوسيتيون_رانك_جلب_بيرسوناليزاتيون": "pytextrank.positionrank.PositionRank.get_personalization",
    "بيتيكسترانك_بوسيتيونرانك_بوسيتيون_رانك_فاكتوري": "pytextrank.positionrank.PositionRankFactory",
    "بيتيكسترانك_بياسيدرانك_بياسيد_نص_رانك": "pytextrank.biasedrank.BiasedTextRank",
    "بيتيكسترانك_بياسيدرانك_بياسيد_نص_رانك_تشانج_فوكوس": "pytextrank.biasedrank.BiasedTextRank.change_focus",
    "بيتيكسترانك_بياسيدرانك_بياسيد_نص_رانك_جلب_بيرسوناليزاتيون": "pytextrank.biasedrank.BiasedTextRank.get_personalization",
    "بيتيكسترانك_بياسيدرانك_بياسيد_نص_رانك_فاكتوري": "pytextrank.biasedrank.BiasedTextRankFactory",
    "بيتيكسترانك_توبيكرانك_توبيك_رانك": "pytextrank.topicrank.TopicRank",
    "بيتيكسترانك_توبيكرانك_توبيك_رانك_ريسيت": "pytextrank.topicrank.TopicRank.reset",
    "بيتيكسترانك_توبيكرانك_توبيك_رانك_فاكتوري": "pytextrank.topicrank.TopicRankFactory",
    "بيتيكسترانك_توبيكرانك_توبيك_رانك_كالك_تيكسترانك": "pytextrank.topicrank.TopicRank.calc_textrank",
    "بيتيكسترانك_فيرسيون_جلب_ريبو_فيرسيون": "pytextrank.version.get_repo_version",
    "بيتيكسترانك_وتيل_افتراضي_سكروبير": "pytextrank.util.default_scrubber",
    "بيتيكسترانك_وتيل_جراوبي_ابلي": "pytextrank.util.groupby_apply",
    "بيتيكسترانك_وتيل_صفّي_كوتيس": "pytextrank.util.filter_quotes",
    "بيتيكسترانك_وتيل_قسّم_جرافس": "pytextrank.util.split_grafs",
    "بيتيكسترانك_وتيل_مانياكال_سكروبير": "pytextrank.util.maniacal_scrubber",
}

PYTEXTRANK_CONSTS = {
    "بيتيكسترانك_فيرسيون_REPO_HASH": "pytextrank.version.REPO_HASH",
    "بيتيكسترانك_فيرسيون_REPO_TAGS": "pytextrank.version.REPO_TAGS",
}

IMPORT_MODULES = ['pytextrank', 'pytextrank.base', 'pytextrank.biasedrank', 'pytextrank.positionrank', 'pytextrank.topicrank', 'pytextrank.util', 'pytextrank.version']
IMPORT_CHECK = r"(?<![\w.])(?:pytextrank)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEXTRANK_HELP = [
    "# pytextrank - مكتبة pytextrank للغة APL",
]

_PYTEXTRANK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytextrank_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEXTRANK_CONSTS:
        return PYTEXTRANK_CONSTS[word]
    if word in PYTEXTRANK_FUNCS:
        return PYTEXTRANK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEXTRANK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEXTRANK_TOKEN.sub(_pytextrank_replace, text)
