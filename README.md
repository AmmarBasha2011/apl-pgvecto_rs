Last updated: 2026-12-05

# مكتبة pgvecto_rs للغة APL

مكتبة pgvecto_rs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pgvecto_rs`.

## التثبيت

```
عمار مكتبة تحميل pgvecto_rs
```

أو من داخل مشروعك:

```apl
استورد pgvecto_rs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pgvecto_rs`، فلازم تكون متسطبة:

```
pip install pgvecto-rs
```

## الكلمات اللي بتضيفها

**199 عنصراً عربياً** (الدوال: 196، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بجفيكتو_رس_أنواع_بفيكتور_بيناري_فيكتور` | `pgvecto_rs.types.bvector.BinaryVector` | دالة |
| `بجفيكتو_رس_أنواع_بفيكتور_بيناري_فيكتور_إلى_بيناري` | `pgvecto_rs.types.bvector.BinaryVector.to_binary` | دالة |
| `بجفيكتو_رس_أنواع_بفيكتور_بيناري_فيكتور_إلى_قائمة` | `pgvecto_rs.types.bvector.BinaryVector.to_list` | دالة |
| `بجفيكتو_رس_أنواع_بفيكتور_بيناري_فيكتور_إلى_نص` | `pgvecto_rs.types.bvector.BinaryVector.to_text` | دالة |
| `بجفيكتو_رس_أنواع_بفيكتور_بيناري_فيكتور_إلى_نومبي` | `pgvecto_rs.types.bvector.BinaryVector.to_numpy` | دالة |
| `بجفيكتو_رس_أنواع_بفيكتور_بيناري_فيكتور_ديمينسيونس` | `pgvecto_rs.types.bvector.BinaryVector.dimensions` | دالة |
| `بجفيكتو_رس_أنواع_بفيكتور_بيناري_فيكتور_فروم_بيناري` | `pgvecto_rs.types.bvector.BinaryVector.from_binary` | دالة |
| `بجفيكتو_رس_أنواع_بفيكتور_بيناري_فيكتور_فروم_نص` | `pgvecto_rs.types.bvector.BinaryVector.from_text` | دالة |
| `بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور` | `pgvecto_rs.types.svector.SparseVector` | دالة |
| `بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_إلى_بيناري` | `pgvecto_rs.types.svector.SparseVector.to_binary` | دالة |
| `بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_إلى_قائمة` | `pgvecto_rs.types.svector.SparseVector.to_list` | دالة |
| `بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_إلى_كو` | `pgvecto_rs.types.svector.SparseVector.to_coo` | دالة |
| `بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_إلى_نص` | `pgvecto_rs.types.svector.SparseVector.to_text` | دالة |
| `بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_إلى_نومبي` | `pgvecto_rs.types.svector.SparseVector.to_numpy` | دالة |
| `بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_ديمينسيونس` | `pgvecto_rs.types.svector.SparseVector.dimensions` | دالة |
| `بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_فروم_أجزاء` | `pgvecto_rs.types.svector.SparseVector.from_parts` | دالة |
| `بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_فروم_بيناري` | `pgvecto_rs.types.svector.SparseVector.from_binary` | دالة |
| `بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_فروم_نص` | `pgvecto_rs.types.svector.SparseVector.from_text` | دالة |
| `بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_قيم` | `pgvecto_rs.types.svector.SparseVector.values` | دالة |
| `بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_ينديسيس` | `pgvecto_rs.types.svector.SparseVector.indices` | دالة |
| `بجفيكتو_رس_أنواع_سفيكتور_نو_افتراضي` | `pgvecto_rs.types.svector.NoDefault` | دالة |
| `بجفيكتو_رس_أنواع_فهرس_فلات` | `pgvecto_rs.types.index.Flat` | دالة |
| `بجفيكتو_رس_أنواع_فهرس_فلات_فرّغ` | `pgvecto_rs.types.index.Flat.dump` | دالة |
| `بجفيكتو_رس_أنواع_فهرس_فهرس_خيار` | `pgvecto_rs.types.index.IndexOption` | دالة |
| `بجفيكتو_رس_أنواع_فهرس_فهرس_خيار_دومبس` | `pgvecto_rs.types.index.IndexOption.dumps` | دالة |
| `بجفيكتو_رس_أنواع_فهرس_فهرس_خيار_فرّغ` | `pgvecto_rs.types.index.IndexOption.dump` | دالة |
| `بجفيكتو_رس_أنواع_فهرس_كوانتيزاتيون` | `pgvecto_rs.types.index.Quantization` | دالة |
| `بجفيكتو_رس_أنواع_فهرس_كوانتيزاتيون_فرّغ` | `pgvecto_rs.types.index.Quantization.dump` | دالة |
| `بجفيكتو_رس_أنواع_فهرس_هنسو` | `pgvecto_rs.types.index.Hnsw` | دالة |
| `بجفيكتو_رس_أنواع_فهرس_هنسو_فرّغ` | `pgvecto_rs.types.index.Hnsw.dump` | دالة |
| `بجفيكتو_رس_أنواع_فهرس_يف` | `pgvecto_rs.types.index.Ivf` | دالة |
| `بجفيكتو_رس_أنواع_فهرس_يف_فرّغ` | `pgvecto_rs.types.index.Ivf.dump` | دالة |
| `بجفيكتو_رس_أنواع_فيكتور_فيكتور` | `pgvecto_rs.types.vector.Vector` | دالة |
| `بجفيكتو_رس_أنواع_فيكتور_فيكتور_إلى_بيناري` | `pgvecto_rs.types.vector.Vector.to_binary` | دالة |
| `بجفيكتو_رس_أنواع_فيكتور_فيكتور_إلى_قائمة` | `pgvecto_rs.types.vector.Vector.to_list` | دالة |
| `بجفيكتو_رس_أنواع_فيكتور_فيكتور_إلى_نص` | `pgvecto_rs.types.vector.Vector.to_text` | دالة |
| `بجفيكتو_رس_أنواع_فيكتور_فيكتور_إلى_نومبي` | `pgvecto_rs.types.vector.Vector.to_numpy` | دالة |
| `بجفيكتو_رس_أنواع_فيكتور_فيكتور_ديمينسيونس` | `pgvecto_rs.types.vector.Vector.dimensions` | دالة |
| `بجفيكتو_رس_أنواع_فيكتور_فيكتور_فروم_بيناري` | `pgvecto_rs.types.vector.Vector.from_binary` | دالة |
| `بجفيكتو_رس_أنواع_فيكتور_فيكتور_فروم_نص` | `pgvecto_rs.types.vector.Vector.from_text` | دالة |
| `بجفيكتو_رس_أنواع_فيكف_16_عشري_16_فيكتور` | `pgvecto_rs.types.vecf16.Float16Vector` | دالة |
| `بجفيكتو_رس_أنواع_فيكف_16_عشري_16_فيكتور_فروم_بيناري` | `pgvecto_rs.types.vecf16.Float16Vector.from_binary` | دالة |
| `بجفيكتو_رس_بسيكوبج_بفيكتور_بيناري_فيكتور_بيناري_دومبير` | `pgvecto_rs.psycopg.bvector.BinaryVectorBinaryDumper` | دالة |
| `بجفيكتو_رس_بسيكوبج_بفيكتور_بيناري_فيكتور_بيناري_دومبير_فرّغ` | `pgvecto_rs.psycopg.bvector.BinaryVectorBinaryDumper.dump` | دالة |
| `بجفيكتو_رس_بسيكوبج_بفيكتور_بيناري_فيكتور_بيناري_لودير` | `pgvecto_rs.psycopg.bvector.BinaryVectorBinaryLoader` | دالة |
| `بجفيكتو_رس_بسيكوبج_بفيكتور_بيناري_فيكتور_بيناري_لودير_حمّل` | `pgvecto_rs.psycopg.bvector.BinaryVectorBinaryLoader.load` | دالة |
| `بجفيكتو_رس_بسيكوبج_بفيكتور_بيناري_فيكتور_دومبير` | `pgvecto_rs.psycopg.bvector.BinaryVectorDumper` | دالة |
| `بجفيكتو_رس_بسيكوبج_بفيكتور_بيناري_فيكتور_دومبير_فرّغ` | `pgvecto_rs.psycopg.bvector.BinaryVectorDumper.dump` | دالة |
| `بجفيكتو_رس_بسيكوبج_بفيكتور_بيناري_فيكتور_لودير` | `pgvecto_rs.psycopg.bvector.BinaryVectorLoader` | دالة |
| `بجفيكتو_رس_بسيكوبج_بفيكتور_بيناري_فيكتور_لودير_حمّل` | `pgvecto_rs.psycopg.bvector.BinaryVectorLoader.load` | دالة |
| `بجفيكتو_رس_بسيكوبج_بفيكتور_ريجيستير_بفيكتور_معلومات` | `pgvecto_rs.psycopg.bvector.register_bvector_info` | دالة |
| `بجفيكتو_رس_بسيكوبج_ريجيستير_ريجيستير_فيكتور` | `pgvecto_rs.psycopg.register.register_vector` | دالة |
| `بجفيكتو_رس_بسيكوبج_ريجيستير_ريجيستير_فيكتور_اسينك` | `pgvecto_rs.psycopg.register.register_vector_async` | دالة |
| `بجفيكتو_رس_بسيكوبج_سفيكتور_ريجيستير_سفيكتور_معلومات` | `pgvecto_rs.psycopg.svector.register_svector_info` | دالة |
| `بجفيكتو_رس_بسيكوبج_سفيكتور_سبارس_فيكتور_بيناري_دومبير` | `pgvecto_rs.psycopg.svector.SparseVectorBinaryDumper` | دالة |
| `بجفيكتو_رس_بسيكوبج_سفيكتور_سبارس_فيكتور_بيناري_دومبير_فرّغ` | `pgvecto_rs.psycopg.svector.SparseVectorBinaryDumper.dump` | دالة |
| `بجفيكتو_رس_بسيكوبج_سفيكتور_سبارس_فيكتور_بيناري_لودير` | `pgvecto_rs.psycopg.svector.SparseVectorBinaryLoader` | دالة |
| `بجفيكتو_رس_بسيكوبج_سفيكتور_سبارس_فيكتور_بيناري_لودير_حمّل` | `pgvecto_rs.psycopg.svector.SparseVectorBinaryLoader.load` | دالة |
| `بجفيكتو_رس_بسيكوبج_سفيكتور_سبارس_فيكتور_دومبير` | `pgvecto_rs.psycopg.svector.SparseVectorDumper` | دالة |
| `بجفيكتو_رس_بسيكوبج_سفيكتور_سبارس_فيكتور_دومبير_فرّغ` | `pgvecto_rs.psycopg.svector.SparseVectorDumper.dump` | دالة |
| `بجفيكتو_رس_بسيكوبج_سفيكتور_سبارس_فيكتور_لودير` | `pgvecto_rs.psycopg.svector.SparseVectorLoader` | دالة |
| `بجفيكتو_رس_بسيكوبج_سفيكتور_سبارس_فيكتور_لودير_حمّل` | `pgvecto_rs.psycopg.svector.SparseVectorLoader.load` | دالة |
| `بجفيكتو_رس_بسيكوبج_فيكتور_ريجيستير_فيكتور_معلومات` | `pgvecto_rs.psycopg.vector.register_vector_info` | دالة |
| `بجفيكتو_رس_بسيكوبج_فيكتور_فيكتور_بيناري_دومبير` | `pgvecto_rs.psycopg.vector.VectorBinaryDumper` | دالة |
| `بجفيكتو_رس_بسيكوبج_فيكتور_فيكتور_بيناري_دومبير_فرّغ` | `pgvecto_rs.psycopg.vector.VectorBinaryDumper.dump` | دالة |
| `بجفيكتو_رس_بسيكوبج_فيكتور_فيكتور_بيناري_لودير` | `pgvecto_rs.psycopg.vector.VectorBinaryLoader` | دالة |
| `بجفيكتو_رس_بسيكوبج_فيكتور_فيكتور_بيناري_لودير_حمّل` | `pgvecto_rs.psycopg.vector.VectorBinaryLoader.load` | دالة |
| `بجفيكتو_رس_بسيكوبج_فيكتور_فيكتور_دومبير` | `pgvecto_rs.psycopg.vector.VectorDumper` | دالة |
| `بجفيكتو_رس_بسيكوبج_فيكتور_فيكتور_دومبير_فرّغ` | `pgvecto_rs.psycopg.vector.VectorDumper.dump` | دالة |
| `بجفيكتو_رس_بسيكوبج_فيكتور_فيكتور_لودير` | `pgvecto_rs.psycopg.vector.VectorLoader` | دالة |
| `بجفيكتو_رس_بسيكوبج_فيكتور_فيكتور_لودير_حمّل` | `pgvecto_rs.psycopg.vector.VectorLoader.load` | دالة |
| `بجفيكتو_رس_بسيكوبج_فيكف_16_ريجيستير_فيكف_16_معلومات` | `pgvecto_rs.psycopg.vecf16.register_vecf16_info` | دالة |
| `بجفيكتو_رس_بسيكوبج_فيكف_16_عشري_16_فيكتور_بيناري_دومبير` | `pgvecto_rs.psycopg.vecf16.Float16VectorBinaryDumper` | دالة |
| `بجفيكتو_رس_بسيكوبج_فيكف_16_عشري_16_فيكتور_بيناري_دومبير_فرّغ` | `pgvecto_rs.psycopg.vecf16.Float16VectorBinaryDumper.dump` | دالة |
| `بجفيكتو_رس_بسيكوبج_فيكف_16_عشري_16_فيكتور_بيناري_لودير` | `pgvecto_rs.psycopg.vecf16.Float16VectorBinaryLoader` | دالة |
| `بجفيكتو_رس_بسيكوبج_فيكف_16_عشري_16_فيكتور_بيناري_لودير_حمّل` | `pgvecto_rs.psycopg.vecf16.Float16VectorBinaryLoader.load` | دالة |
| `بجفيكتو_رس_بسيكوبج_فيكف_16_عشري_16_فيكتور_دومبير` | `pgvecto_rs.psycopg.vecf16.Float16VectorDumper` | دالة |
| `بجفيكتو_رس_بسيكوبج_فيكف_16_عشري_16_فيكتور_دومبير_فرّغ` | `pgvecto_rs.psycopg.vecf16.Float16VectorDumper.dump` | دالة |
| `بجفيكتو_رس_بسيكوبج_فيكف_16_عشري_16_فيكتور_لودير` | `pgvecto_rs.psycopg.vecf16.Float16VectorLoader` | دالة |
| `بجفيكتو_رس_بسيكوبج_فيكف_16_عشري_16_فيكتور_لودير_حمّل` | `pgvecto_rs.psycopg.vecf16.Float16VectorLoader.load` | دالة |
| `بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فورم_فيلد` | `pgvecto_rs.django.bvector.BinaryVectorFormField` | دالة |
| `بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فورم_فيلد_إلى_بيثون` | `pgvecto_rs.django.bvector.BinaryVectorFormField.to_python` | دالة |
| `بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فيلد` | `pgvecto_rs.django.bvector.BinaryVectorField` | دالة |
| `بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فيلد_إلى_بيثون` | `pgvecto_rs.django.bvector.BinaryVectorField.to_python` | دالة |
| `بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فيلد_جلب_بريب_قيمة` | `pgvecto_rs.django.bvector.BinaryVectorField.get_prep_value` | دالة |
| `بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فيلد_دب_نوع` | `pgvecto_rs.django.bvector.BinaryVectorField.db_type` | دالة |
| `بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فيلد_ديكونستروكت` | `pgvecto_rs.django.bvector.BinaryVectorField.deconstruct` | دالة |
| `بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فيلد_فروم_دب_قيمة` | `pgvecto_rs.django.bvector.BinaryVectorField.from_db_value` | دالة |
| `بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فيلد_فورمفيلد` | `pgvecto_rs.django.bvector.BinaryVectorField.formfield` | دالة |
| `بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فيلد_قيمة_إلى_نص` | `pgvecto_rs.django.bvector.BinaryVectorField.value_to_string` | دالة |
| `بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_ويدجيت` | `pgvecto_rs.django.bvector.BinaryVectorWidget` | دالة |
| `بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_ويدجيت_فورمات_قيمة` | `pgvecto_rs.django.bvector.BinaryVectorWidget.format_value` | دالة |
| `بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فورم_فيلد` | `pgvecto_rs.django.svector.SparseVectorFormField` | دالة |
| `بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فورم_فيلد_إلى_بيثون` | `pgvecto_rs.django.svector.SparseVectorFormField.to_python` | دالة |
| `بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فيلد` | `pgvecto_rs.django.svector.SparseVectorField` | دالة |
| `بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فيلد_إلى_بيثون` | `pgvecto_rs.django.svector.SparseVectorField.to_python` | دالة |
| `بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فيلد_جلب_بريب_قيمة` | `pgvecto_rs.django.svector.SparseVectorField.get_prep_value` | دالة |
| `بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فيلد_دب_نوع` | `pgvecto_rs.django.svector.SparseVectorField.db_type` | دالة |
| `بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فيلد_ديكونستروكت` | `pgvecto_rs.django.svector.SparseVectorField.deconstruct` | دالة |
| `بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فيلد_فروم_دب_قيمة` | `pgvecto_rs.django.svector.SparseVectorField.from_db_value` | دالة |
| `بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فيلد_فورمفيلد` | `pgvecto_rs.django.svector.SparseVectorField.formfield` | دالة |
| `بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فيلد_قيمة_إلى_نص` | `pgvecto_rs.django.svector.SparseVectorField.value_to_string` | دالة |
| `بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_ويدجيت` | `pgvecto_rs.django.svector.SparseVectorWidget` | دالة |
| `بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_ويدجيت_فورمات_قيمة` | `pgvecto_rs.django.svector.SparseVectorWidget.format_value` | دالة |
| `بجفيكتو_رس_دجانجو_فونكتيونس_L_2_ديستانك` | `pgvecto_rs.django.functions.L2Distance` | دالة |
| `بجفيكتو_رس_دجانجو_فونكتيونس_أقصى_ينير_ضرب` | `pgvecto_rs.django.functions.MaxInnerProduct` | دالة |
| `بجفيكتو_رس_دجانجو_فونكتيونس_جاكارد_ديستانك` | `pgvecto_rs.django.functions.JaccardDistance` | دالة |
| `بجفيكتو_رس_دجانجو_فونكتيونس_ديستانك_أساس` | `pgvecto_rs.django.functions.DistanceBase` | دالة |
| `بجفيكتو_رس_دجانجو_فونكتيونس_كوسين_ديستانك` | `pgvecto_rs.django.functions.CosineDistance` | دالة |
| `بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فورم_فيلد` | `pgvecto_rs.django.vector.VectorFormField` | دالة |
| `بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فورم_فيلد_إلى_بيثون` | `pgvecto_rs.django.vector.VectorFormField.to_python` | دالة |
| `بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فورم_فيلد_يملك_تشانجيد` | `pgvecto_rs.django.vector.VectorFormField.has_changed` | دالة |
| `بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد` | `pgvecto_rs.django.vector.VectorField` | دالة |
| `بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد_إلى_بيثون` | `pgvecto_rs.django.vector.VectorField.to_python` | دالة |
| `بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد_جلب_بريب_قيمة` | `pgvecto_rs.django.vector.VectorField.get_prep_value` | دالة |
| `بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد_دب_نوع` | `pgvecto_rs.django.vector.VectorField.db_type` | دالة |
| `بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد_ديكونستروكت` | `pgvecto_rs.django.vector.VectorField.deconstruct` | دالة |
| `بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد_شغّل_فاليداتورس` | `pgvecto_rs.django.vector.VectorField.run_validators` | دالة |
| `بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد_فاليدات` | `pgvecto_rs.django.vector.VectorField.validate` | دالة |
| `بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد_فروم_دب_قيمة` | `pgvecto_rs.django.vector.VectorField.from_db_value` | دالة |
| `بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد_فورمفيلد` | `pgvecto_rs.django.vector.VectorField.formfield` | دالة |
| `بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد_قيمة_إلى_نص` | `pgvecto_rs.django.vector.VectorField.value_to_string` | دالة |
| `بجفيكتو_رس_دجانجو_فيكتور_فيكتور_ويدجيت` | `pgvecto_rs.django.vector.VectorWidget` | دالة |
| `بجفيكتو_رس_دجانجو_فيكتور_فيكتور_ويدجيت_فورمات_قيمة` | `pgvecto_rs.django.vector.VectorWidget.format_value` | دالة |
| `بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فورم_فيلد` | `pgvecto_rs.django.vecf16.Float16VectorFormField` | دالة |
| `بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فورم_فيلد_إلى_بيثون` | `pgvecto_rs.django.vecf16.Float16VectorFormField.to_python` | دالة |
| `بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فورم_فيلد_يملك_تشانجيد` | `pgvecto_rs.django.vecf16.Float16VectorFormField.has_changed` | دالة |
| `بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد` | `pgvecto_rs.django.vecf16.Float16VectorField` | دالة |
| `بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد_إلى_بيثون` | `pgvecto_rs.django.vecf16.Float16VectorField.to_python` | دالة |
| `بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد_جلب_بريب_قيمة` | `pgvecto_rs.django.vecf16.Float16VectorField.get_prep_value` | دالة |
| `بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد_دب_نوع` | `pgvecto_rs.django.vecf16.Float16VectorField.db_type` | دالة |
| `بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد_ديكونستروكت` | `pgvecto_rs.django.vecf16.Float16VectorField.deconstruct` | دالة |
| `بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد_شغّل_فاليداتورس` | `pgvecto_rs.django.vecf16.Float16VectorField.run_validators` | دالة |
| `بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد_فاليدات` | `pgvecto_rs.django.vecf16.Float16VectorField.validate` | دالة |
| `بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد_فروم_دب_قيمة` | `pgvecto_rs.django.vecf16.Float16VectorField.from_db_value` | دالة |
| `بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد_فورمفيلد` | `pgvecto_rs.django.vecf16.Float16VectorField.formfield` | دالة |
| `بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد_قيمة_إلى_نص` | `pgvecto_rs.django.vecf16.Float16VectorField.value_to_string` | دالة |
| `بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_ويدجيت` | `pgvecto_rs.django.vecf16.Float16VectorWidget` | دالة |
| `بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_ويدجيت_فورمات_قيمة` | `pgvecto_rs.django.vecf16.Float16VectorWidget.format_value` | دالة |
| `بجفيكتو_رس_دجانجو_يكستينسيونس_فيكتور_يكستينسيون` | `pgvecto_rs.django.extensions.VectorExtension` | دالة |
| `بجفيكتو_رس_دجانجو_ينديكسيس_فلات_فهرس` | `pgvecto_rs.django.indexes.FlatIndex` | دالة |
| `بجفيكتو_رس_دجانجو_ينديكسيس_فلات_فهرس_جلب_ويث_بارامس` | `pgvecto_rs.django.indexes.FlatIndex.get_with_params` | دالة |
| `بجفيكتو_رس_دجانجو_ينديكسيس_فلات_فهرس_ديكونستروكت` | `pgvecto_rs.django.indexes.FlatIndex.deconstruct` | دالة |
| `بجفيكتو_رس_دجانجو_ينديكسيس_فهرس_أساس` | `pgvecto_rs.django.indexes.IndexBase` | دالة |
| `بجفيكتو_رس_دجانجو_ينديكسيس_فهرس_أساس_ديكونستروكت` | `pgvecto_rs.django.indexes.IndexBase.deconstruct` | دالة |
| `بجفيكتو_رس_دجانجو_ينديكسيس_هنسو_فهرس` | `pgvecto_rs.django.indexes.HnswIndex` | دالة |
| `بجفيكتو_رس_دجانجو_ينديكسيس_هنسو_فهرس_جلب_ويث_بارامس` | `pgvecto_rs.django.indexes.HnswIndex.get_with_params` | دالة |
| `بجفيكتو_رس_دجانجو_ينديكسيس_هنسو_فهرس_ديكونستروكت` | `pgvecto_rs.django.indexes.HnswIndex.deconstruct` | دالة |
| `بجفيكتو_رس_دجانجو_ينديكسيس_يف_فهرس` | `pgvecto_rs.django.indexes.IvfIndex` | دالة |
| `بجفيكتو_رس_دجانجو_ينديكسيس_يف_فهرس_جلب_ويث_بارامس` | `pgvecto_rs.django.indexes.IvfIndex.get_with_params` | دالة |
| `بجفيكتو_رس_دجانجو_ينديكسيس_يف_فهرس_ديكونستروكت` | `pgvecto_rs.django.indexes.IvfIndex.deconstruct` | دالة |
| `بجفيكتو_رس_سدك_ريكورد_ريكورد` | `pgvecto_rs.sdk.record.Record` | دالة |
| `بجفيكتو_رس_سدك_ريكورد_ريكورد_ORM` | `pgvecto_rs.sdk.record.RecordORM` | دالة |
| `بجفيكتو_رس_سدك_ريكورد_ريكورد_فروم_نص` | `pgvecto_rs.sdk.record.Record.from_text` | دالة |
| `بجفيكتو_رس_سدك_ريكورد_ريكورد_فروم_ورم` | `pgvecto_rs.sdk.record.Record.from_orm` | دالة |
| `بجفيكتو_رس_سدك_ريكورد_فريد` | `pgvecto_rs.sdk.record.Unique` | دالة |
| `بجفيكتو_رس_سدك_ريكورد_فريد_ماك` | `pgvecto_rs.sdk.record.Unique.make` | دالة |
| `بجفيكتو_رس_سدك_ريكورد_كولومن` | `pgvecto_rs.sdk.record.Column` | دالة |
| `بجفيكتو_رس_سدك_فيلتيرس_ميتا_يحتوي` | `pgvecto_rs.sdk.filters.meta_contains` | دالة |
| `بجفيكتو_رس_سدك_كلينت_PG_فيكتو_رس` | `pgvecto_rs.sdk.client.PGVectoRs` | دالة |
| `بجفيكتو_رس_سدك_كلينت_PG_فيكتو_رس_أدرج` | `pgvecto_rs.sdk.client.PGVectoRs.insert` | دالة |
| `بجفيكتو_رس_سدك_كلينت_PG_فيكتو_رس_أسقط` | `pgvecto_rs.sdk.client.PGVectoRs.drop` | دالة |
| `بجفيكتو_رس_سدك_كلينت_PG_فيكتو_رس_احذف` | `pgvecto_rs.sdk.client.PGVectoRs.delete` | دالة |
| `بجفيكتو_رس_سدك_كلينت_PG_فيكتو_رس_احذف_حسب_يدس` | `pgvecto_rs.sdk.client.PGVectoRs.delete_by_ids` | دالة |
| `بجفيكتو_رس_سدك_كلينت_PG_فيكتو_رس_احذف_كل` | `pgvecto_rs.sdk.client.PGVectoRs.delete_all` | دالة |
| `بجفيكتو_رس_سدك_كلينت_PG_فيكتو_رس_رو_عدد` | `pgvecto_rs.sdk.client.PGVectoRs.row_count` | دالة |
| `بجفيكتو_رس_سدك_كلينت_PG_فيكتو_رس_سيرتش` | `pgvecto_rs.sdk.client.PGVectoRs.search` | دالة |
| `بجفيكتو_رس_سدك_كلينت_تابل_فاكتوري` | `pgvecto_rs.sdk.client.table_factory` | دالة |
| `بجفيكتو_رس_سقلالتشيمي_بفيكتور_بفيكتور` | `pgvecto_rs.sqlalchemy.bvector.BVECTOR` | دالة |
| `بجفيكتو_رس_سقلالتشيمي_بفيكتور_بفيكتور_بيند_بروسيسور` | `pgvecto_rs.sqlalchemy.bvector.BVECTOR.bind_processor` | دالة |
| `بجفيكتو_رس_سقلالتشيمي_بفيكتور_بفيكتور_جلب_كول_سبيك` | `pgvecto_rs.sqlalchemy.bvector.BVECTOR.get_col_spec` | دالة |
| `بجفيكتو_رس_سقلالتشيمي_بفيكتور_بفيكتور_نتيجة_بروسيسور` | `pgvecto_rs.sqlalchemy.bvector.BVECTOR.result_processor` | دالة |
| `بجفيكتو_رس_سقلالتشيمي_سفيكتور_سفيكتور` | `pgvecto_rs.sqlalchemy.svector.SVECTOR` | دالة |
| `بجفيكتو_رس_سقلالتشيمي_سفيكتور_سفيكتور_بيند_بروسيسور` | `pgvecto_rs.sqlalchemy.svector.SVECTOR.bind_processor` | دالة |
| `بجفيكتو_رس_سقلالتشيمي_سفيكتور_سفيكتور_جلب_كول_سبيك` | `pgvecto_rs.sqlalchemy.svector.SVECTOR.get_col_spec` | دالة |
| `بجفيكتو_رس_سقلالتشيمي_سفيكتور_سفيكتور_نتيجة_بروسيسور` | `pgvecto_rs.sqlalchemy.svector.SVECTOR.result_processor` | دالة |
| `بجفيكتو_رس_سقلالتشيمي_فيكتور_فيكتور` | `pgvecto_rs.sqlalchemy.vector.VECTOR` | دالة |
| `بجفيكتو_رس_سقلالتشيمي_فيكتور_فيكتور_بيند_بروسيسور` | `pgvecto_rs.sqlalchemy.vector.VECTOR.bind_processor` | دالة |
| `بجفيكتو_رس_سقلالتشيمي_فيكتور_فيكتور_جلب_كول_سبيك` | `pgvecto_rs.sqlalchemy.vector.VECTOR.get_col_spec` | دالة |
| `بجفيكتو_رس_سقلالتشيمي_فيكتور_فيكتور_نتيجة_بروسيسور` | `pgvecto_rs.sqlalchemy.vector.VECTOR.result_processor` | دالة |
| `بجفيكتو_رس_سقلالتشيمي_فيكف_16_فيكف16` | `pgvecto_rs.sqlalchemy.vecf16.VECF16` | دالة |
| `بجفيكتو_رس_سقلالتشيمي_فيكف_16_فيكف16_بيند_بروسيسور` | `pgvecto_rs.sqlalchemy.vecf16.VECF16.bind_processor` | دالة |
| `بجفيكتو_رس_سقلالتشيمي_فيكف_16_فيكف16_جلب_كول_سبيك` | `pgvecto_rs.sqlalchemy.vecf16.VECF16.get_col_spec` | دالة |
| `بجفيكتو_رس_سقلالتشيمي_فيكف_16_فيكف16_نتيجة_بروسيسور` | `pgvecto_rs.sqlalchemy.vecf16.VECF16.result_processor` | دالة |
| `بجفيكتو_رس_يرورس_ND_اري_ديمينسيون_خطأ` | `pgvecto_rs.errors.NDArrayDimensionError` | دالة |
| `بجفيكتو_رس_يرورس_PG_فيكتو_رس_خطأ` | `pgvecto_rs.errors.PGVectoRsError` | دالة |
| `بجفيكتو_رس_يرورس_إلى_DB_ديم_ونيكوال_خطأ` | `pgvecto_rs.errors.ToDBDimUnequalError` | دالة |
| `بجفيكتو_رس_يرورس_سبارس_ديم_ونيكوال_خطأ` | `pgvecto_rs.errors.SparseDimUnequalError` | دالة |
| `بجفيكتو_رس_يرورس_سبارس_ديمينسيون_خطأ` | `pgvecto_rs.errors.SparseDimensionError` | دالة |
| `بجفيكتو_رس_يرورس_سبارس_شاب_خطأ` | `pgvecto_rs.errors.SparseShapeError` | دالة |
| `بجفيكتو_رس_يرورس_سبارس_ميسينج_ارج_خطأ` | `pgvecto_rs.errors.SparseMissingArgError` | دالة |
| `بجفيكتو_رس_يرورس_سبارس_يكسترا_ارج_خطأ` | `pgvecto_rs.errors.SparseExtraArgError` | دالة |
| `بجفيكتو_رس_يرورس_عدد_روس_يستيمات_كوند_خطأ` | `pgvecto_rs.errors.CountRowsEstimateCondError` | دالة |
| `بجفيكتو_رس_يرورس_فيكتور_ديمينسيون_خطأ` | `pgvecto_rs.errors.VectorDimensionError` | دالة |
| `بجفيكتو_رس_يرورس_نص_بارس_خطأ` | `pgvecto_rs.errors.TextParseError` | دالة |
| `بجفيكتو_رس_يرورس_نوع_نوت_فاوند_خطأ` | `pgvecto_rs.errors.TypeNotFoundError` | دالة |
| `بجفيكتو_رس_سدك_ريكورد_كولومن_META` | `pgvecto_rs.sdk.record.Column.META` | ثابت |
| `بجفيكتو_رس_سدك_ريكورد_كولومن_TEXT` | `pgvecto_rs.sdk.record.Column.TEXT` | ثابت |
| `بجفيكتو_رس_سدك_ريكورد_كولومن_يمبيدينج` | `pgvecto_rs.sdk.record.Column.EMBEDDING` | ثابت |
