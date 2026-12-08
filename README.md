# مكتبة methylmap للغة APL

مكتبة methylmap للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `methylmap`.

## التثبيت

```
عمار مكتبة تحميل methylmap
```

أو من داخل مشروعك:

```apl
استورد methylmap
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `methylmap`، فلازم تكون متسطبة:

```
pip install methylmap
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 40، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميثيلماب_انوتاتيون_اسيجن_كولورس_إلى_جينيس` | `methylmap.annotation.assign_colors_to_genes` | دالة |
| `ميثيلماب_انوتاتيون_انوت_ملف_نوع` | `methylmap.annotation.annot_file_type` | دالة |
| `ميثيلماب_انوتاتيون_انوتاتيون_ترانسكريبتس` | `methylmap.annotation.annotation_transcripts` | دالة |
| `ميثيلماب_انوتاتيون_بارس_انوتاتيون` | `methylmap.annotation.parse_annotation` | دالة |
| `ميثيلماب_انوتاتيون_ترانسكريبت` | `methylmap.annotation.Transcript` | دالة |
| `ميثيلماب_انوتاتيون_ترانسكريبتس_ين_نافذة` | `methylmap.annotation.transcripts_in_window` | دالة |
| `ميثيلماب_انوتاتيون_جف_انوتاتيون` | `methylmap.annotation.gff_annotation` | دالة |
| `ميثيلماب_انوتاتيون_ماك_بير_جين_انوت_سطر_تراك` | `methylmap.annotation.make_per_gene_annot_line_trace` | دالة |
| `ميثيلماب_انوتاتيون_ماك_بير_يكسون_ارو_تراك` | `methylmap.annotation.make_per_exon_arrow_trace` | دالة |
| `ميثيلماب_بروسيس_1000_جينوميس_بروسيس_1000_جينوميس` | `methylmap.process_1000Genomes.process_1000Genomes` | دالة |
| `ميثيلماب_بلوتس_إنشاء_اوتبوت` | `methylmap.plots.create_output` | دالة |
| `ميثيلماب_بلوتس_إنشاء_اوتبوت_ميثيلماب` | `methylmap.plots.create_output_methylmap` | دالة |
| `ميثيلماب_بلوتس_إنشاء_سوبلوتس` | `methylmap.plots.create_subplots` | دالة |
| `ميثيلماب_بلوتس_بلوت_ميثيلاتيون` | `methylmap.plots.plot_methylation` | دالة |
| `ميثيلماب_بلوتس_هتمل_اوتبوت` | `methylmap.plots.html_output` | دالة |
| `ميثيلماب_ديندرو_ماك_ديندرو` | `methylmap.dendro.make_dendro` | دالة |
| `ميثيلماب_ريجيون_ريجيون` | `methylmap.region.Region` | دالة |
| `ميثيلماب_ميثيلماب_بروسير_ينفورماتيون` | `methylmap.methylmap.browser_information` | دالة |
| `ميثيلماب_ميثيلماب_بروسيس_فيج` | `methylmap.methylmap.process_fig` | دالة |
| `ميثيلماب_ميثيلماب_جلب_ارجس` | `methylmap.methylmap.get_args` | دالة |
| `ميثيلماب_ميثيلماب_دك_ستور` | `methylmap.methylmap.dcc_store` | دالة |
| `ميثيلماب_ميثيلماب_فاليدات_ينبوت` | `methylmap.methylmap.validate_input` | دالة |
| `ميثيلماب_ميثيلماب_مود_فريق_بيانات` | `methylmap.methylmap.mod_freq_data` | دالة |
| `ميثيلماب_ميثيلماب_ميث_بروسير` | `methylmap.methylmap.meth_browser` | دالة |
| `ميثيلماب_ميثيلماب_مين` | `methylmap.methylmap.main` | دالة |
| `ميثيلماب_ميثيلماب_نافذة_ينبوت` | `methylmap.methylmap.window_input` | دالة |
| `ميثيلماب_ميثيلماب_ينبوت_بوكس` | `methylmap.methylmap.input_box` | دالة |
| `ميثيلماب_يمبورت_بيانات_اقرأ_مودس` | `methylmap.import_data.read_mods` | دالة |
| `ميثيلماب_يمبورت_بيانات_بارس_بام` | `methylmap.import_data.parse_bam` | دالة |
| `ميثيلماب_يمبورت_بيانات_بارس_مودفريكوينسيتابل` | `methylmap.import_data.parse_modfrequencytable` | دالة |
| `ميثيلماب_يمبورت_بيانات_بارس_نانوبوليش` | `methylmap.import_data.parse_nanopolish` | دالة |
| `ميثيلماب_يمبورت_بيانات_بارس_وفيرفيوتابل` | `methylmap.import_data.parse_overviewtable` | دالة |
| `ميثيلماب_يمبورت_بيانات_بروسيس_سينجل_ملف` | `methylmap.import_data.process_single_file` | دالة |
| `ميثيلماب_يمبورت_بيانات_بروسيس_مودكيت_تسف` | `methylmap.import_data.process_modkit_tsv` | دالة |
| `ميثيلماب_يمبورت_بيانات_تشيك_مودكيت` | `methylmap.import_data.check_modkit` | دالة |
| `ميثيلماب_يمبورت_بيانات_شغّل_مودكيت_بيليوب` | `methylmap.import_data.run_modkit_pileup` | دالة |
| `ميثيلماب_يمبورت_بيانات_ملف_سنيفير` | `methylmap.import_data.file_sniffer` | دالة |
| `ميثيلماب_يمبورت_بيانات_هل_بام_ملف` | `methylmap.import_data.is_bam_file` | دالة |
| `ميثيلماب_يمبورت_بيانات_هل_جز_ملف` | `methylmap.import_data.is_gz_file` | دالة |
| `ميثيلماب_يمبورت_بيانات_هل_كرام_ملف` | `methylmap.import_data.is_cram_file` | دالة |
