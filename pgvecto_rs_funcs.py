"""مولّد تلقائياً — مكتبة pgvecto_rs لـ APL.

مكتبة pgvecto_rs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pgvecto_rs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PGVECTO_RS_FUNCS = {
    "بجفيكتو_رس_أنواع_بفيكتور_بيناري_فيكتور": "pgvecto_rs.types.bvector.BinaryVector",
    "بجفيكتو_رس_أنواع_بفيكتور_بيناري_فيكتور_إلى_بيناري": "pgvecto_rs.types.bvector.BinaryVector.to_binary",
    "بجفيكتو_رس_أنواع_بفيكتور_بيناري_فيكتور_إلى_قائمة": "pgvecto_rs.types.bvector.BinaryVector.to_list",
    "بجفيكتو_رس_أنواع_بفيكتور_بيناري_فيكتور_إلى_نص": "pgvecto_rs.types.bvector.BinaryVector.to_text",
    "بجفيكتو_رس_أنواع_بفيكتور_بيناري_فيكتور_إلى_نومبي": "pgvecto_rs.types.bvector.BinaryVector.to_numpy",
    "بجفيكتو_رس_أنواع_بفيكتور_بيناري_فيكتور_ديمينسيونس": "pgvecto_rs.types.bvector.BinaryVector.dimensions",
    "بجفيكتو_رس_أنواع_بفيكتور_بيناري_فيكتور_فروم_بيناري": "pgvecto_rs.types.bvector.BinaryVector.from_binary",
    "بجفيكتو_رس_أنواع_بفيكتور_بيناري_فيكتور_فروم_نص": "pgvecto_rs.types.bvector.BinaryVector.from_text",
    "بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور": "pgvecto_rs.types.svector.SparseVector",
    "بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_إلى_بيناري": "pgvecto_rs.types.svector.SparseVector.to_binary",
    "بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_إلى_قائمة": "pgvecto_rs.types.svector.SparseVector.to_list",
    "بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_إلى_كو": "pgvecto_rs.types.svector.SparseVector.to_coo",
    "بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_إلى_نص": "pgvecto_rs.types.svector.SparseVector.to_text",
    "بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_إلى_نومبي": "pgvecto_rs.types.svector.SparseVector.to_numpy",
    "بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_ديمينسيونس": "pgvecto_rs.types.svector.SparseVector.dimensions",
    "بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_فروم_أجزاء": "pgvecto_rs.types.svector.SparseVector.from_parts",
    "بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_فروم_بيناري": "pgvecto_rs.types.svector.SparseVector.from_binary",
    "بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_فروم_نص": "pgvecto_rs.types.svector.SparseVector.from_text",
    "بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_قيم": "pgvecto_rs.types.svector.SparseVector.values",
    "بجفيكتو_رس_أنواع_سفيكتور_سبارس_فيكتور_ينديسيس": "pgvecto_rs.types.svector.SparseVector.indices",
    "بجفيكتو_رس_أنواع_سفيكتور_نو_افتراضي": "pgvecto_rs.types.svector.NoDefault",
    "بجفيكتو_رس_أنواع_فهرس_فلات": "pgvecto_rs.types.index.Flat",
    "بجفيكتو_رس_أنواع_فهرس_فلات_فرّغ": "pgvecto_rs.types.index.Flat.dump",
    "بجفيكتو_رس_أنواع_فهرس_فهرس_خيار": "pgvecto_rs.types.index.IndexOption",
    "بجفيكتو_رس_أنواع_فهرس_فهرس_خيار_دومبس": "pgvecto_rs.types.index.IndexOption.dumps",
    "بجفيكتو_رس_أنواع_فهرس_فهرس_خيار_فرّغ": "pgvecto_rs.types.index.IndexOption.dump",
    "بجفيكتو_رس_أنواع_فهرس_كوانتيزاتيون": "pgvecto_rs.types.index.Quantization",
    "بجفيكتو_رس_أنواع_فهرس_كوانتيزاتيون_فرّغ": "pgvecto_rs.types.index.Quantization.dump",
    "بجفيكتو_رس_أنواع_فهرس_هنسو": "pgvecto_rs.types.index.Hnsw",
    "بجفيكتو_رس_أنواع_فهرس_هنسو_فرّغ": "pgvecto_rs.types.index.Hnsw.dump",
    "بجفيكتو_رس_أنواع_فهرس_يف": "pgvecto_rs.types.index.Ivf",
    "بجفيكتو_رس_أنواع_فهرس_يف_فرّغ": "pgvecto_rs.types.index.Ivf.dump",
    "بجفيكتو_رس_أنواع_فيكتور_فيكتور": "pgvecto_rs.types.vector.Vector",
    "بجفيكتو_رس_أنواع_فيكتور_فيكتور_إلى_بيناري": "pgvecto_rs.types.vector.Vector.to_binary",
    "بجفيكتو_رس_أنواع_فيكتور_فيكتور_إلى_قائمة": "pgvecto_rs.types.vector.Vector.to_list",
    "بجفيكتو_رس_أنواع_فيكتور_فيكتور_إلى_نص": "pgvecto_rs.types.vector.Vector.to_text",
    "بجفيكتو_رس_أنواع_فيكتور_فيكتور_إلى_نومبي": "pgvecto_rs.types.vector.Vector.to_numpy",
    "بجفيكتو_رس_أنواع_فيكتور_فيكتور_ديمينسيونس": "pgvecto_rs.types.vector.Vector.dimensions",
    "بجفيكتو_رس_أنواع_فيكتور_فيكتور_فروم_بيناري": "pgvecto_rs.types.vector.Vector.from_binary",
    "بجفيكتو_رس_أنواع_فيكتور_فيكتور_فروم_نص": "pgvecto_rs.types.vector.Vector.from_text",
    "بجفيكتو_رس_أنواع_فيكف_16_عشري_16_فيكتور": "pgvecto_rs.types.vecf16.Float16Vector",
    "بجفيكتو_رس_أنواع_فيكف_16_عشري_16_فيكتور_فروم_بيناري": "pgvecto_rs.types.vecf16.Float16Vector.from_binary",
    "بجفيكتو_رس_بسيكوبج_بفيكتور_بيناري_فيكتور_بيناري_دومبير": "pgvecto_rs.psycopg.bvector.BinaryVectorBinaryDumper",
    "بجفيكتو_رس_بسيكوبج_بفيكتور_بيناري_فيكتور_بيناري_دومبير_فرّغ": "pgvecto_rs.psycopg.bvector.BinaryVectorBinaryDumper.dump",
    "بجفيكتو_رس_بسيكوبج_بفيكتور_بيناري_فيكتور_بيناري_لودير": "pgvecto_rs.psycopg.bvector.BinaryVectorBinaryLoader",
    "بجفيكتو_رس_بسيكوبج_بفيكتور_بيناري_فيكتور_بيناري_لودير_حمّل": "pgvecto_rs.psycopg.bvector.BinaryVectorBinaryLoader.load",
    "بجفيكتو_رس_بسيكوبج_بفيكتور_بيناري_فيكتور_دومبير": "pgvecto_rs.psycopg.bvector.BinaryVectorDumper",
    "بجفيكتو_رس_بسيكوبج_بفيكتور_بيناري_فيكتور_دومبير_فرّغ": "pgvecto_rs.psycopg.bvector.BinaryVectorDumper.dump",
    "بجفيكتو_رس_بسيكوبج_بفيكتور_بيناري_فيكتور_لودير": "pgvecto_rs.psycopg.bvector.BinaryVectorLoader",
    "بجفيكتو_رس_بسيكوبج_بفيكتور_بيناري_فيكتور_لودير_حمّل": "pgvecto_rs.psycopg.bvector.BinaryVectorLoader.load",
    "بجفيكتو_رس_بسيكوبج_بفيكتور_ريجيستير_بفيكتور_معلومات": "pgvecto_rs.psycopg.bvector.register_bvector_info",
    "بجفيكتو_رس_بسيكوبج_ريجيستير_ريجيستير_فيكتور": "pgvecto_rs.psycopg.register.register_vector",
    "بجفيكتو_رس_بسيكوبج_ريجيستير_ريجيستير_فيكتور_اسينك": "pgvecto_rs.psycopg.register.register_vector_async",
    "بجفيكتو_رس_بسيكوبج_سفيكتور_ريجيستير_سفيكتور_معلومات": "pgvecto_rs.psycopg.svector.register_svector_info",
    "بجفيكتو_رس_بسيكوبج_سفيكتور_سبارس_فيكتور_بيناري_دومبير": "pgvecto_rs.psycopg.svector.SparseVectorBinaryDumper",
    "بجفيكتو_رس_بسيكوبج_سفيكتور_سبارس_فيكتور_بيناري_دومبير_فرّغ": "pgvecto_rs.psycopg.svector.SparseVectorBinaryDumper.dump",
    "بجفيكتو_رس_بسيكوبج_سفيكتور_سبارس_فيكتور_بيناري_لودير": "pgvecto_rs.psycopg.svector.SparseVectorBinaryLoader",
    "بجفيكتو_رس_بسيكوبج_سفيكتور_سبارس_فيكتور_بيناري_لودير_حمّل": "pgvecto_rs.psycopg.svector.SparseVectorBinaryLoader.load",
    "بجفيكتو_رس_بسيكوبج_سفيكتور_سبارس_فيكتور_دومبير": "pgvecto_rs.psycopg.svector.SparseVectorDumper",
    "بجفيكتو_رس_بسيكوبج_سفيكتور_سبارس_فيكتور_دومبير_فرّغ": "pgvecto_rs.psycopg.svector.SparseVectorDumper.dump",
    "بجفيكتو_رس_بسيكوبج_سفيكتور_سبارس_فيكتور_لودير": "pgvecto_rs.psycopg.svector.SparseVectorLoader",
    "بجفيكتو_رس_بسيكوبج_سفيكتور_سبارس_فيكتور_لودير_حمّل": "pgvecto_rs.psycopg.svector.SparseVectorLoader.load",
    "بجفيكتو_رس_بسيكوبج_فيكتور_ريجيستير_فيكتور_معلومات": "pgvecto_rs.psycopg.vector.register_vector_info",
    "بجفيكتو_رس_بسيكوبج_فيكتور_فيكتور_بيناري_دومبير": "pgvecto_rs.psycopg.vector.VectorBinaryDumper",
    "بجفيكتو_رس_بسيكوبج_فيكتور_فيكتور_بيناري_دومبير_فرّغ": "pgvecto_rs.psycopg.vector.VectorBinaryDumper.dump",
    "بجفيكتو_رس_بسيكوبج_فيكتور_فيكتور_بيناري_لودير": "pgvecto_rs.psycopg.vector.VectorBinaryLoader",
    "بجفيكتو_رس_بسيكوبج_فيكتور_فيكتور_بيناري_لودير_حمّل": "pgvecto_rs.psycopg.vector.VectorBinaryLoader.load",
    "بجفيكتو_رس_بسيكوبج_فيكتور_فيكتور_دومبير": "pgvecto_rs.psycopg.vector.VectorDumper",
    "بجفيكتو_رس_بسيكوبج_فيكتور_فيكتور_دومبير_فرّغ": "pgvecto_rs.psycopg.vector.VectorDumper.dump",
    "بجفيكتو_رس_بسيكوبج_فيكتور_فيكتور_لودير": "pgvecto_rs.psycopg.vector.VectorLoader",
    "بجفيكتو_رس_بسيكوبج_فيكتور_فيكتور_لودير_حمّل": "pgvecto_rs.psycopg.vector.VectorLoader.load",
    "بجفيكتو_رس_بسيكوبج_فيكف_16_ريجيستير_فيكف_16_معلومات": "pgvecto_rs.psycopg.vecf16.register_vecf16_info",
    "بجفيكتو_رس_بسيكوبج_فيكف_16_عشري_16_فيكتور_بيناري_دومبير": "pgvecto_rs.psycopg.vecf16.Float16VectorBinaryDumper",
    "بجفيكتو_رس_بسيكوبج_فيكف_16_عشري_16_فيكتور_بيناري_دومبير_فرّغ": "pgvecto_rs.psycopg.vecf16.Float16VectorBinaryDumper.dump",
    "بجفيكتو_رس_بسيكوبج_فيكف_16_عشري_16_فيكتور_بيناري_لودير": "pgvecto_rs.psycopg.vecf16.Float16VectorBinaryLoader",
    "بجفيكتو_رس_بسيكوبج_فيكف_16_عشري_16_فيكتور_بيناري_لودير_حمّل": "pgvecto_rs.psycopg.vecf16.Float16VectorBinaryLoader.load",
    "بجفيكتو_رس_بسيكوبج_فيكف_16_عشري_16_فيكتور_دومبير": "pgvecto_rs.psycopg.vecf16.Float16VectorDumper",
    "بجفيكتو_رس_بسيكوبج_فيكف_16_عشري_16_فيكتور_دومبير_فرّغ": "pgvecto_rs.psycopg.vecf16.Float16VectorDumper.dump",
    "بجفيكتو_رس_بسيكوبج_فيكف_16_عشري_16_فيكتور_لودير": "pgvecto_rs.psycopg.vecf16.Float16VectorLoader",
    "بجفيكتو_رس_بسيكوبج_فيكف_16_عشري_16_فيكتور_لودير_حمّل": "pgvecto_rs.psycopg.vecf16.Float16VectorLoader.load",
    "بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فورم_فيلد": "pgvecto_rs.django.bvector.BinaryVectorFormField",
    "بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فورم_فيلد_إلى_بيثون": "pgvecto_rs.django.bvector.BinaryVectorFormField.to_python",
    "بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فيلد": "pgvecto_rs.django.bvector.BinaryVectorField",
    "بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فيلد_إلى_بيثون": "pgvecto_rs.django.bvector.BinaryVectorField.to_python",
    "بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فيلد_جلب_بريب_قيمة": "pgvecto_rs.django.bvector.BinaryVectorField.get_prep_value",
    "بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فيلد_دب_نوع": "pgvecto_rs.django.bvector.BinaryVectorField.db_type",
    "بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فيلد_ديكونستروكت": "pgvecto_rs.django.bvector.BinaryVectorField.deconstruct",
    "بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فيلد_فروم_دب_قيمة": "pgvecto_rs.django.bvector.BinaryVectorField.from_db_value",
    "بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فيلد_فورمفيلد": "pgvecto_rs.django.bvector.BinaryVectorField.formfield",
    "بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_فيلد_قيمة_إلى_نص": "pgvecto_rs.django.bvector.BinaryVectorField.value_to_string",
    "بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_ويدجيت": "pgvecto_rs.django.bvector.BinaryVectorWidget",
    "بجفيكتو_رس_دجانجو_بفيكتور_بيناري_فيكتور_ويدجيت_فورمات_قيمة": "pgvecto_rs.django.bvector.BinaryVectorWidget.format_value",
    "بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فورم_فيلد": "pgvecto_rs.django.svector.SparseVectorFormField",
    "بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فورم_فيلد_إلى_بيثون": "pgvecto_rs.django.svector.SparseVectorFormField.to_python",
    "بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فيلد": "pgvecto_rs.django.svector.SparseVectorField",
    "بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فيلد_إلى_بيثون": "pgvecto_rs.django.svector.SparseVectorField.to_python",
    "بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فيلد_جلب_بريب_قيمة": "pgvecto_rs.django.svector.SparseVectorField.get_prep_value",
    "بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فيلد_دب_نوع": "pgvecto_rs.django.svector.SparseVectorField.db_type",
    "بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فيلد_ديكونستروكت": "pgvecto_rs.django.svector.SparseVectorField.deconstruct",
    "بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فيلد_فروم_دب_قيمة": "pgvecto_rs.django.svector.SparseVectorField.from_db_value",
    "بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فيلد_فورمفيلد": "pgvecto_rs.django.svector.SparseVectorField.formfield",
    "بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_فيلد_قيمة_إلى_نص": "pgvecto_rs.django.svector.SparseVectorField.value_to_string",
    "بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_ويدجيت": "pgvecto_rs.django.svector.SparseVectorWidget",
    "بجفيكتو_رس_دجانجو_سفيكتور_سبارس_فيكتور_ويدجيت_فورمات_قيمة": "pgvecto_rs.django.svector.SparseVectorWidget.format_value",
    "بجفيكتو_رس_دجانجو_فونكتيونس_L_2_ديستانك": "pgvecto_rs.django.functions.L2Distance",
    "بجفيكتو_رس_دجانجو_فونكتيونس_أقصى_ينير_ضرب": "pgvecto_rs.django.functions.MaxInnerProduct",
    "بجفيكتو_رس_دجانجو_فونكتيونس_جاكارد_ديستانك": "pgvecto_rs.django.functions.JaccardDistance",
    "بجفيكتو_رس_دجانجو_فونكتيونس_ديستانك_أساس": "pgvecto_rs.django.functions.DistanceBase",
    "بجفيكتو_رس_دجانجو_فونكتيونس_كوسين_ديستانك": "pgvecto_rs.django.functions.CosineDistance",
    "بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فورم_فيلد": "pgvecto_rs.django.vector.VectorFormField",
    "بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فورم_فيلد_إلى_بيثون": "pgvecto_rs.django.vector.VectorFormField.to_python",
    "بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فورم_فيلد_يملك_تشانجيد": "pgvecto_rs.django.vector.VectorFormField.has_changed",
    "بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد": "pgvecto_rs.django.vector.VectorField",
    "بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد_إلى_بيثون": "pgvecto_rs.django.vector.VectorField.to_python",
    "بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد_جلب_بريب_قيمة": "pgvecto_rs.django.vector.VectorField.get_prep_value",
    "بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد_دب_نوع": "pgvecto_rs.django.vector.VectorField.db_type",
    "بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد_ديكونستروكت": "pgvecto_rs.django.vector.VectorField.deconstruct",
    "بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد_شغّل_فاليداتورس": "pgvecto_rs.django.vector.VectorField.run_validators",
    "بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد_فاليدات": "pgvecto_rs.django.vector.VectorField.validate",
    "بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد_فروم_دب_قيمة": "pgvecto_rs.django.vector.VectorField.from_db_value",
    "بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد_فورمفيلد": "pgvecto_rs.django.vector.VectorField.formfield",
    "بجفيكتو_رس_دجانجو_فيكتور_فيكتور_فيلد_قيمة_إلى_نص": "pgvecto_rs.django.vector.VectorField.value_to_string",
    "بجفيكتو_رس_دجانجو_فيكتور_فيكتور_ويدجيت": "pgvecto_rs.django.vector.VectorWidget",
    "بجفيكتو_رس_دجانجو_فيكتور_فيكتور_ويدجيت_فورمات_قيمة": "pgvecto_rs.django.vector.VectorWidget.format_value",
    "بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فورم_فيلد": "pgvecto_rs.django.vecf16.Float16VectorFormField",
    "بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فورم_فيلد_إلى_بيثون": "pgvecto_rs.django.vecf16.Float16VectorFormField.to_python",
    "بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فورم_فيلد_يملك_تشانجيد": "pgvecto_rs.django.vecf16.Float16VectorFormField.has_changed",
    "بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد": "pgvecto_rs.django.vecf16.Float16VectorField",
    "بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد_إلى_بيثون": "pgvecto_rs.django.vecf16.Float16VectorField.to_python",
    "بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد_جلب_بريب_قيمة": "pgvecto_rs.django.vecf16.Float16VectorField.get_prep_value",
    "بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد_دب_نوع": "pgvecto_rs.django.vecf16.Float16VectorField.db_type",
    "بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد_ديكونستروكت": "pgvecto_rs.django.vecf16.Float16VectorField.deconstruct",
    "بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد_شغّل_فاليداتورس": "pgvecto_rs.django.vecf16.Float16VectorField.run_validators",
    "بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد_فاليدات": "pgvecto_rs.django.vecf16.Float16VectorField.validate",
    "بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد_فروم_دب_قيمة": "pgvecto_rs.django.vecf16.Float16VectorField.from_db_value",
    "بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد_فورمفيلد": "pgvecto_rs.django.vecf16.Float16VectorField.formfield",
    "بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_فيلد_قيمة_إلى_نص": "pgvecto_rs.django.vecf16.Float16VectorField.value_to_string",
    "بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_ويدجيت": "pgvecto_rs.django.vecf16.Float16VectorWidget",
    "بجفيكتو_رس_دجانجو_فيكف_16_عشري_16_فيكتور_ويدجيت_فورمات_قيمة": "pgvecto_rs.django.vecf16.Float16VectorWidget.format_value",
    "بجفيكتو_رس_دجانجو_يكستينسيونس_فيكتور_يكستينسيون": "pgvecto_rs.django.extensions.VectorExtension",
    "بجفيكتو_رس_دجانجو_ينديكسيس_فلات_فهرس": "pgvecto_rs.django.indexes.FlatIndex",
    "بجفيكتو_رس_دجانجو_ينديكسيس_فلات_فهرس_جلب_ويث_بارامس": "pgvecto_rs.django.indexes.FlatIndex.get_with_params",
    "بجفيكتو_رس_دجانجو_ينديكسيس_فلات_فهرس_ديكونستروكت": "pgvecto_rs.django.indexes.FlatIndex.deconstruct",
    "بجفيكتو_رس_دجانجو_ينديكسيس_فهرس_أساس": "pgvecto_rs.django.indexes.IndexBase",
    "بجفيكتو_رس_دجانجو_ينديكسيس_فهرس_أساس_ديكونستروكت": "pgvecto_rs.django.indexes.IndexBase.deconstruct",
    "بجفيكتو_رس_دجانجو_ينديكسيس_هنسو_فهرس": "pgvecto_rs.django.indexes.HnswIndex",
    "بجفيكتو_رس_دجانجو_ينديكسيس_هنسو_فهرس_جلب_ويث_بارامس": "pgvecto_rs.django.indexes.HnswIndex.get_with_params",
    "بجفيكتو_رس_دجانجو_ينديكسيس_هنسو_فهرس_ديكونستروكت": "pgvecto_rs.django.indexes.HnswIndex.deconstruct",
    "بجفيكتو_رس_دجانجو_ينديكسيس_يف_فهرس": "pgvecto_rs.django.indexes.IvfIndex",
    "بجفيكتو_رس_دجانجو_ينديكسيس_يف_فهرس_جلب_ويث_بارامس": "pgvecto_rs.django.indexes.IvfIndex.get_with_params",
    "بجفيكتو_رس_دجانجو_ينديكسيس_يف_فهرس_ديكونستروكت": "pgvecto_rs.django.indexes.IvfIndex.deconstruct",
    "بجفيكتو_رس_سدك_ريكورد_ريكورد": "pgvecto_rs.sdk.record.Record",
    "بجفيكتو_رس_سدك_ريكورد_ريكورد_ORM": "pgvecto_rs.sdk.record.RecordORM",
    "بجفيكتو_رس_سدك_ريكورد_ريكورد_فروم_نص": "pgvecto_rs.sdk.record.Record.from_text",
    "بجفيكتو_رس_سدك_ريكورد_ريكورد_فروم_ورم": "pgvecto_rs.sdk.record.Record.from_orm",
    "بجفيكتو_رس_سدك_ريكورد_فريد": "pgvecto_rs.sdk.record.Unique",
    "بجفيكتو_رس_سدك_ريكورد_فريد_ماك": "pgvecto_rs.sdk.record.Unique.make",
    "بجفيكتو_رس_سدك_ريكورد_كولومن": "pgvecto_rs.sdk.record.Column",
    "بجفيكتو_رس_سدك_فيلتيرس_ميتا_يحتوي": "pgvecto_rs.sdk.filters.meta_contains",
    "بجفيكتو_رس_سدك_كلينت_PG_فيكتو_رس": "pgvecto_rs.sdk.client.PGVectoRs",
    "بجفيكتو_رس_سدك_كلينت_PG_فيكتو_رس_أدرج": "pgvecto_rs.sdk.client.PGVectoRs.insert",
    "بجفيكتو_رس_سدك_كلينت_PG_فيكتو_رس_أسقط": "pgvecto_rs.sdk.client.PGVectoRs.drop",
    "بجفيكتو_رس_سدك_كلينت_PG_فيكتو_رس_احذف": "pgvecto_rs.sdk.client.PGVectoRs.delete",
    "بجفيكتو_رس_سدك_كلينت_PG_فيكتو_رس_احذف_حسب_يدس": "pgvecto_rs.sdk.client.PGVectoRs.delete_by_ids",
    "بجفيكتو_رس_سدك_كلينت_PG_فيكتو_رس_احذف_كل": "pgvecto_rs.sdk.client.PGVectoRs.delete_all",
    "بجفيكتو_رس_سدك_كلينت_PG_فيكتو_رس_رو_عدد": "pgvecto_rs.sdk.client.PGVectoRs.row_count",
    "بجفيكتو_رس_سدك_كلينت_PG_فيكتو_رس_سيرتش": "pgvecto_rs.sdk.client.PGVectoRs.search",
    "بجفيكتو_رس_سدك_كلينت_تابل_فاكتوري": "pgvecto_rs.sdk.client.table_factory",
    "بجفيكتو_رس_سقلالتشيمي_بفيكتور_بفيكتور": "pgvecto_rs.sqlalchemy.bvector.BVECTOR",
    "بجفيكتو_رس_سقلالتشيمي_بفيكتور_بفيكتور_بيند_بروسيسور": "pgvecto_rs.sqlalchemy.bvector.BVECTOR.bind_processor",
    "بجفيكتو_رس_سقلالتشيمي_بفيكتور_بفيكتور_جلب_كول_سبيك": "pgvecto_rs.sqlalchemy.bvector.BVECTOR.get_col_spec",
    "بجفيكتو_رس_سقلالتشيمي_بفيكتور_بفيكتور_نتيجة_بروسيسور": "pgvecto_rs.sqlalchemy.bvector.BVECTOR.result_processor",
    "بجفيكتو_رس_سقلالتشيمي_سفيكتور_سفيكتور": "pgvecto_rs.sqlalchemy.svector.SVECTOR",
    "بجفيكتو_رس_سقلالتشيمي_سفيكتور_سفيكتور_بيند_بروسيسور": "pgvecto_rs.sqlalchemy.svector.SVECTOR.bind_processor",
    "بجفيكتو_رس_سقلالتشيمي_سفيكتور_سفيكتور_جلب_كول_سبيك": "pgvecto_rs.sqlalchemy.svector.SVECTOR.get_col_spec",
    "بجفيكتو_رس_سقلالتشيمي_سفيكتور_سفيكتور_نتيجة_بروسيسور": "pgvecto_rs.sqlalchemy.svector.SVECTOR.result_processor",
    "بجفيكتو_رس_سقلالتشيمي_فيكتور_فيكتور": "pgvecto_rs.sqlalchemy.vector.VECTOR",
    "بجفيكتو_رس_سقلالتشيمي_فيكتور_فيكتور_بيند_بروسيسور": "pgvecto_rs.sqlalchemy.vector.VECTOR.bind_processor",
    "بجفيكتو_رس_سقلالتشيمي_فيكتور_فيكتور_جلب_كول_سبيك": "pgvecto_rs.sqlalchemy.vector.VECTOR.get_col_spec",
    "بجفيكتو_رس_سقلالتشيمي_فيكتور_فيكتور_نتيجة_بروسيسور": "pgvecto_rs.sqlalchemy.vector.VECTOR.result_processor",
    "بجفيكتو_رس_سقلالتشيمي_فيكف_16_فيكف16": "pgvecto_rs.sqlalchemy.vecf16.VECF16",
    "بجفيكتو_رس_سقلالتشيمي_فيكف_16_فيكف16_بيند_بروسيسور": "pgvecto_rs.sqlalchemy.vecf16.VECF16.bind_processor",
    "بجفيكتو_رس_سقلالتشيمي_فيكف_16_فيكف16_جلب_كول_سبيك": "pgvecto_rs.sqlalchemy.vecf16.VECF16.get_col_spec",
    "بجفيكتو_رس_سقلالتشيمي_فيكف_16_فيكف16_نتيجة_بروسيسور": "pgvecto_rs.sqlalchemy.vecf16.VECF16.result_processor",
    "بجفيكتو_رس_يرورس_ND_اري_ديمينسيون_خطأ": "pgvecto_rs.errors.NDArrayDimensionError",
    "بجفيكتو_رس_يرورس_PG_فيكتو_رس_خطأ": "pgvecto_rs.errors.PGVectoRsError",
    "بجفيكتو_رس_يرورس_إلى_DB_ديم_ونيكوال_خطأ": "pgvecto_rs.errors.ToDBDimUnequalError",
    "بجفيكتو_رس_يرورس_سبارس_ديم_ونيكوال_خطأ": "pgvecto_rs.errors.SparseDimUnequalError",
    "بجفيكتو_رس_يرورس_سبارس_ديمينسيون_خطأ": "pgvecto_rs.errors.SparseDimensionError",
    "بجفيكتو_رس_يرورس_سبارس_شاب_خطأ": "pgvecto_rs.errors.SparseShapeError",
    "بجفيكتو_رس_يرورس_سبارس_ميسينج_ارج_خطأ": "pgvecto_rs.errors.SparseMissingArgError",
    "بجفيكتو_رس_يرورس_سبارس_يكسترا_ارج_خطأ": "pgvecto_rs.errors.SparseExtraArgError",
    "بجفيكتو_رس_يرورس_عدد_روس_يستيمات_كوند_خطأ": "pgvecto_rs.errors.CountRowsEstimateCondError",
    "بجفيكتو_رس_يرورس_فيكتور_ديمينسيون_خطأ": "pgvecto_rs.errors.VectorDimensionError",
    "بجفيكتو_رس_يرورس_نص_بارس_خطأ": "pgvecto_rs.errors.TextParseError",
    "بجفيكتو_رس_يرورس_نوع_نوت_فاوند_خطأ": "pgvecto_rs.errors.TypeNotFoundError",
}

PGVECTO_RS_CONSTS = {
    "بجفيكتو_رس_سدك_ريكورد_كولومن_META": "pgvecto_rs.sdk.record.Column.META",
    "بجفيكتو_رس_سدك_ريكورد_كولومن_TEXT": "pgvecto_rs.sdk.record.Column.TEXT",
    "بجفيكتو_رس_سدك_ريكورد_كولومن_يمبيدينج": "pgvecto_rs.sdk.record.Column.EMBEDDING",
}

IMPORT_MODULES = ['pgvecto_rs', 'pgvecto_rs.django.bvector', 'pgvecto_rs.django.extensions', 'pgvecto_rs.django.functions', 'pgvecto_rs.django.indexes', 'pgvecto_rs.django.svector', 'pgvecto_rs.django.vecf16', 'pgvecto_rs.django.vector', 'pgvecto_rs.errors', 'pgvecto_rs.psycopg.bvector', 'pgvecto_rs.psycopg.register', 'pgvecto_rs.psycopg.svector', 'pgvecto_rs.psycopg.vecf16', 'pgvecto_rs.psycopg.vector', 'pgvecto_rs.sdk.client', 'pgvecto_rs.sdk.filters', 'pgvecto_rs.sdk.record', 'pgvecto_rs.sqlalchemy.bvector', 'pgvecto_rs.sqlalchemy.svector', 'pgvecto_rs.sqlalchemy.vecf16', 'pgvecto_rs.sqlalchemy.vector', 'pgvecto_rs.types.bvector', 'pgvecto_rs.types.index', 'pgvecto_rs.types.svector', 'pgvecto_rs.types.vecf16', 'pgvecto_rs.types.vector']
IMPORT_CHECK = r"(?<![\w.])(?:pgvecto_rs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PGVECTO_RS_HELP = [
    "# pgvecto_rs - مكتبة pgvecto_rs للغة APL",
]

_PGVECTO_RS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pgvecto_rs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PGVECTO_RS_CONSTS:
        return PGVECTO_RS_CONSTS[word]
    if word in PGVECTO_RS_FUNCS:
        return PGVECTO_RS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PGVECTO_RS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PGVECTO_RS_TOKEN.sub(_pgvecto_rs_replace, text)
