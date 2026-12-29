Last updated: 2026-12-01

# مكتبة toolz للغة APL

أدوات البرمجة الوظيفية. كلمات عربية للغة APL تلف حزمة Python الحقيقية `toolz`.

## التثبيت

```
عمار مكتبة تحميل toolz
```

أو من داخل مشروعك:

```apl
استورد toolz
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `toolz`، فلازم تكون متسطبة:

```
pip install toolz
```

## الكلمات اللي بتضيفها

**84 عنصراً عربياً** (الدوال: 80، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تولز_ديكتولز_اسوك` | `toolz.dicttoolz.assoc` | دالة |
| `تولز_ديكتولز_اسوك_ين` | `toolz.dicttoolz.assoc_in` | دالة |
| `تولز_ديكتولز_جلب_ين` | `toolz.dicttoolz.get_in` | دالة |
| `تولز_ديكتولز_حدّث_ين` | `toolz.dicttoolz.update_in` | دالة |
| `تولز_ديكتولز_ديسوك` | `toolz.dicttoolz.dissoc` | دالة |
| `تولز_ديكتولز_فالفيلتير` | `toolz.dicttoolz.valfilter` | دالة |
| `تولز_ديكتولز_فالماب` | `toolz.dicttoolz.valmap` | دالة |
| `تولز_ديكتولز_كيفيلتير` | `toolz.dicttoolz.keyfilter` | دالة |
| `تولز_ديكتولز_كيماب` | `toolz.dicttoolz.keymap` | دالة |
| `تولز_ديكتولز_ميرج` | `toolz.dicttoolz.merge` | دالة |
| `تولز_ديكتولز_ميرج_ويث` | `toolz.dicttoolz.merge_with` | دالة |
| `تولز_ديكتولز_يتيماب` | `toolz.dicttoolz.itemmap` | دالة |
| `تولز_ديكتولز_يتيمفيلتير` | `toolz.dicttoolz.itemfilter` | دالة |
| `تولز_ريسيبيس_بارتيتيونبي` | `toolz.recipes.partitionby` | دالة |
| `تولز_ريسيبيس_كاونتبي` | `toolz.recipes.countby` | دالة |
| `تولز_ساندبوكس_باراليل_فولد` | `toolz.sandbox.parallel.fold` | دالة |
| `تولز_ساندبوكس_كور_فك_الضم` | `toolz.sandbox.core.unzip` | دالة |
| `تولز_ساندبوكس_كور_يكواليتي_هاش_مفتاح` | `toolz.sandbox.core.EqualityHashKey` | دالة |
| `تولز_فونكتولز_ابلي` | `toolz.functoolz.apply` | دالة |
| `تولز_فونكتولز_بيب` | `toolz.functoolz.pipe` | دالة |
| `تولز_فونكتولز_ثريد_آخر` | `toolz.functoolz.thread_last` | دالة |
| `تولز_فونكتولز_ثريد_أول` | `toolz.functoolz.thread_first` | دالة |
| `تولز_فونكتولز_جوكست` | `toolz.functoolz.juxt` | دالة |
| `تولز_فونكتولز_دو` | `toolz.functoolz.do` | دالة |
| `تولز_فونكتولز_ريتورن_لاشيء` | `toolz.functoolz.return_none` | دالة |
| `تولز_فونكتولز_كوري` | `toolz.functoolz.curry` | دالة |
| `تولز_فونكتولز_كوري_استدعاء` | `toolz.functoolz.curry.call` | دالة |
| `تولز_فونكتولز_كوري_بيند` | `toolz.functoolz.curry.bind` | دالة |
| `تولز_فونكتولز_كومبليمينت` | `toolz.functoolz.complement` | دالة |
| `تولز_فونكتولز_كومبوس` | `toolz.functoolz.Compose` | دالة |
| `تولز_فونكتولز_كومبوس_2` | `toolz.functoolz.compose` | دالة |
| `تولز_فونكتولز_كومبوس_يسار` | `toolz.functoolz.compose_left` | دالة |
| `تولز_فونكتولز_نوم_ريكويريد_ارجس` | `toolz.functoolz.num_required_args` | دالة |
| `تولز_فونكتولز_هل_اريتي` | `toolz.functoolz.is_arity` | دالة |
| `تولز_فونكتولز_هل_بارتيال_ارجس` | `toolz.functoolz.is_partial_args` | دالة |
| `تولز_فونكتولز_هل_فاليد_ارجس` | `toolz.functoolz.is_valid_args` | دالة |
| `تولز_فونكتولز_يدينتيتي` | `toolz.functoolz.identity` | دالة |
| `تولز_فونكتولز_يكسيبتس` | `toolz.functoolz.excepts` | دالة |
| `تولز_فونكتولز_يملك_فارارجس` | `toolz.functoolz.has_varargs` | دالة |
| `تولز_فونكتولز_يملك_كيوردس` | `toolz.functoolz.has_keywords` | دالة |
| `تولز_فونكتولز_ينستانسيبروبيرتي` | `toolz.functoolz.instanceproperty` | دالة |
| `تولز_فونكتولز_ينستانك_بروبيرتي` | `toolz.functoolz.InstanceProperty` | دالة |
| `تولز_وتيلس_ريسيس` | `toolz.utils.raises` | دالة |
| `تولز_يتيرتولز_آخر` | `toolz.itertoolz.last` | دالة |
| `تولز_يتيرتولز_أسقط` | `toolz.itertoolz.drop` | دالة |
| `تولز_يتيرتولز_أول` | `toolz.itertoolz.first` | دالة |
| `تولز_يتيرتولز_احذف` | `toolz.itertoolz.remove` | دالة |
| `تولز_يتيرتولز_اربط` | `toolz.itertoolz.join` | دالة |
| `تولز_يتيرتولز_اطّلع` | `toolz.itertoolz.peek` | دالة |
| `تولز_يتيرتولز_الترتيب` | `toolz.itertoolz.nth` | دالة |
| `تولز_يتيرتولز_بلوك` | `toolz.itertoolz.pluck` | دالة |
| `تولز_يتيرتولز_بيكن` | `toolz.itertoolz.peekn` | دالة |
| `تولز_يتيرتولز_تشابك` | `toolz.itertoolz.interleave` | دالة |
| `تولز_يتيرتولز_توبك` | `toolz.itertoolz.topk` | دالة |
| `تولز_يتيرتولز_ثانية` | `toolz.itertoolz.second` | دالة |
| `تولز_يتيرتولز_جراوبي` | `toolz.itertoolz.groupby` | دالة |
| `تولز_يتيرتولز_جلب` | `toolz.itertoolz.get` | دالة |
| `تولز_يتيرتولز_جيتير` | `toolz.itertoolz.getter` | دالة |
| `تولز_يتيرتولز_خذ` | `toolz.itertoolz.take` | دالة |
| `تولز_يتيرتولز_خذ_الترتيب` | `toolz.itertoolz.take_nth` | دالة |
| `تولز_يتيرتولز_ديف` | `toolz.itertoolz.diff` | دالة |
| `تولز_يتيرتولز_ذيل` | `toolz.itertoolz.tail` | دالة |
| `تولز_يتيرتولز_راكم` | `toolz.itertoolz.accumulate` | دالة |
| `تولز_يتيرتولز_ريدوسيبي` | `toolz.itertoolz.reduceby` | دالة |
| `تولز_يتيرتولز_عدد` | `toolz.itertoolz.count` | دالة |
| `تولز_يتيرتولز_عشوائي_عينة` | `toolz.itertoolz.random_sample` | دالة |
| `تولز_يتيرتولز_فريد` | `toolz.itertoolz.unique` | دالة |
| `تولز_يتيرتولز_فريكوينسيس` | `toolz.itertoolz.frequencies` | دالة |
| `تولز_يتيرتولز_قسّم` | `toolz.itertoolz.partition` | دالة |
| `تولز_يتيرتولز_قسّم_كل` | `toolz.itertoolz.partition_all` | دالة |
| `تولز_يتيرتولز_كرر` | `toolz.itertoolz.iterate` | دالة |
| `تولز_يتيرتولز_كونس` | `toolz.itertoolz.cons` | دالة |
| `تولز_يتيرتولز_كونكات` | `toolz.itertoolz.concat` | دالة |
| `تولز_يتيرتولز_كونكاتف` | `toolz.itertoolz.concatv` | دالة |
| `تولز_يتيرتولز_مابكات` | `toolz.itertoolz.mapcat` | دالة |
| `تولز_يتيرتولز_منزلق_نافذة` | `toolz.itertoolz.sliding_window` | دالة |
| `تولز_يتيرتولز_ميرج_مرتب` | `toolz.itertoolz.merge_sorted` | دالة |
| `تولز_يتيرتولز_يسديستينكت` | `toolz.itertoolz.isdistinct` | دالة |
| `تولز_يتيرتولز_يسيتيرابل` | `toolz.itertoolz.isiterable` | دالة |
| `تولز_يتيرتولز_ينتيربوس` | `toolz.itertoolz.interpose` | دالة |
| `تولز_فونكتولز_PYPY` | `toolz.functoolz.PYPY` | ثابت |
| `تولز_كومباتيبيليتي_PY3` | `toolz.compatibility.PY3` | ثابت |
| `تولز_كومباتيبيليتي_PY34` | `toolz.compatibility.PY34` | ثابت |
| `تولز_كومباتيبيليتي_PYPY` | `toolz.compatibility.PYPY` | ثابت |
