# مكتبة pytextrank للغة APL

مكتبة pytextrank للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytextrank`.

## التثبيت

```
عمار مكتبة تحميل pytextrank
```

أو من داخل مشروعك:

```apl
استورد pytextrank
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytextrank`، فلازم تكون متسطبة:

```
pip install pytextrank
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 36، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيكسترانك_أساس_أساس_نص_رانك` | `pytextrank.base.BaseTextRank` | دالة |
| `بيتيكسترانك_أساس_أساس_نص_رانك_اكتب_دوت` | `pytextrank.base.BaseTextRank.write_dot` | دالة |
| `بيتيكسترانك_أساس_أساس_نص_رانك_بلوت_كيفراسيس` | `pytextrank.base.BaseTextRank.plot_keyphrases` | دالة |
| `بيتيكسترانك_أساس_أساس_نص_رانك_جلب_بيرسوناليزاتيون` | `pytextrank.base.BaseTextRank.get_personalization` | دالة |
| `بيتيكسترانك_أساس_أساس_نص_رانك_جلب_ونيت_فيكتور` | `pytextrank.base.BaseTextRank.get_unit_vector` | دالة |
| `بيتيكسترانك_أساس_أساس_نص_رانك_ريسيت` | `pytextrank.base.BaseTextRank.reset` | دالة |
| `بيتيكسترانك_أساس_أساس_نص_رانك_سوماري` | `pytextrank.base.BaseTextRank.summary` | دالة |
| `بيتيكسترانك_أساس_أساس_نص_رانك_سيجمينت_باراجرافس` | `pytextrank.base.BaseTextRank.segment_paragraphs` | دالة |
| `بيتيكسترانك_أساس_أساس_نص_رانك_فاكتوري` | `pytextrank.base.BaseTextRankFactory` | دالة |
| `بيتيكسترانك_أساس_أساس_نص_رانك_كالك_تيكسترانك` | `pytextrank.base.BaseTextRank.calc_textrank` | دالة |
| `بيتيكسترانك_أساس_أساس_نص_رانك_كالك_سينت_ديست` | `pytextrank.base.BaseTextRank.calc_sent_dist` | دالة |
| `بيتيكسترانك_أساس_باراجراف` | `pytextrank.base.Paragraph` | دالة |
| `بيتيكسترانك_أساس_سينتينك` | `pytextrank.base.Sentence` | دالة |
| `بيتيكسترانك_أساس_سينتينك_نص` | `pytextrank.base.Sentence.text` | دالة |
| `بيتيكسترانك_أساس_سينتينك_يمبتي` | `pytextrank.base.Sentence.empty` | دالة |
| `بيتيكسترانك_أساس_فراس` | `pytextrank.base.Phrase` | دالة |
| `بيتيكسترانك_أساس_فيكتور_يليم` | `pytextrank.base.VectorElem` | دالة |
| `بيتيكسترانك_أساس_ليما` | `pytextrank.base.Lemma` | دالة |
| `بيتيكسترانك_أساس_ليما_لابيل` | `pytextrank.base.Lemma.label` | دالة |
| `بيتيكسترانك_بوسيتيونرانك_بوسيتيون_رانك` | `pytextrank.positionrank.PositionRank` | دالة |
| `بيتيكسترانك_بوسيتيونرانك_بوسيتيون_رانك_جلب_بيرسوناليزاتيون` | `pytextrank.positionrank.PositionRank.get_personalization` | دالة |
| `بيتيكسترانك_بوسيتيونرانك_بوسيتيون_رانك_فاكتوري` | `pytextrank.positionrank.PositionRankFactory` | دالة |
| `بيتيكسترانك_بياسيدرانك_بياسيد_نص_رانك` | `pytextrank.biasedrank.BiasedTextRank` | دالة |
| `بيتيكسترانك_بياسيدرانك_بياسيد_نص_رانك_تشانج_فوكوس` | `pytextrank.biasedrank.BiasedTextRank.change_focus` | دالة |
| `بيتيكسترانك_بياسيدرانك_بياسيد_نص_رانك_جلب_بيرسوناليزاتيون` | `pytextrank.biasedrank.BiasedTextRank.get_personalization` | دالة |
| `بيتيكسترانك_بياسيدرانك_بياسيد_نص_رانك_فاكتوري` | `pytextrank.biasedrank.BiasedTextRankFactory` | دالة |
| `بيتيكسترانك_توبيكرانك_توبيك_رانك` | `pytextrank.topicrank.TopicRank` | دالة |
| `بيتيكسترانك_توبيكرانك_توبيك_رانك_ريسيت` | `pytextrank.topicrank.TopicRank.reset` | دالة |
| `بيتيكسترانك_توبيكرانك_توبيك_رانك_فاكتوري` | `pytextrank.topicrank.TopicRankFactory` | دالة |
| `بيتيكسترانك_توبيكرانك_توبيك_رانك_كالك_تيكسترانك` | `pytextrank.topicrank.TopicRank.calc_textrank` | دالة |
| `بيتيكسترانك_فيرسيون_جلب_ريبو_فيرسيون` | `pytextrank.version.get_repo_version` | دالة |
| `بيتيكسترانك_وتيل_افتراضي_سكروبير` | `pytextrank.util.default_scrubber` | دالة |
| `بيتيكسترانك_وتيل_جراوبي_ابلي` | `pytextrank.util.groupby_apply` | دالة |
| `بيتيكسترانك_وتيل_صفّي_كوتيس` | `pytextrank.util.filter_quotes` | دالة |
| `بيتيكسترانك_وتيل_قسّم_جرافس` | `pytextrank.util.split_grafs` | دالة |
| `بيتيكسترانك_وتيل_مانياكال_سكروبير` | `pytextrank.util.maniacal_scrubber` | دالة |
| `بيتيكسترانك_فيرسيون_REPO_HASH` | `pytextrank.version.REPO_HASH` | ثابت |
| `بيتيكسترانك_فيرسيون_REPO_TAGS` | `pytextrank.version.REPO_TAGS` | ثابت |
