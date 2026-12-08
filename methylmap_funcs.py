"""مولّد تلقائياً — مكتبة methylmap لـ APL.

مكتبة methylmap للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية methylmap، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

METHYLMAP_FUNCS = {
    "ميثيلماب_انوتاتيون_اسيجن_كولورس_إلى_جينيس": "methylmap.annotation.assign_colors_to_genes",
    "ميثيلماب_انوتاتيون_انوت_ملف_نوع": "methylmap.annotation.annot_file_type",
    "ميثيلماب_انوتاتيون_انوتاتيون_ترانسكريبتس": "methylmap.annotation.annotation_transcripts",
    "ميثيلماب_انوتاتيون_بارس_انوتاتيون": "methylmap.annotation.parse_annotation",
    "ميثيلماب_انوتاتيون_ترانسكريبت": "methylmap.annotation.Transcript",
    "ميثيلماب_انوتاتيون_ترانسكريبتس_ين_نافذة": "methylmap.annotation.transcripts_in_window",
    "ميثيلماب_انوتاتيون_جف_انوتاتيون": "methylmap.annotation.gff_annotation",
    "ميثيلماب_انوتاتيون_ماك_بير_جين_انوت_سطر_تراك": "methylmap.annotation.make_per_gene_annot_line_trace",
    "ميثيلماب_انوتاتيون_ماك_بير_يكسون_ارو_تراك": "methylmap.annotation.make_per_exon_arrow_trace",
    "ميثيلماب_بروسيس_1000_جينوميس_بروسيس_1000_جينوميس": "methylmap.process_1000Genomes.process_1000Genomes",
    "ميثيلماب_بلوتس_إنشاء_اوتبوت": "methylmap.plots.create_output",
    "ميثيلماب_بلوتس_إنشاء_اوتبوت_ميثيلماب": "methylmap.plots.create_output_methylmap",
    "ميثيلماب_بلوتس_إنشاء_سوبلوتس": "methylmap.plots.create_subplots",
    "ميثيلماب_بلوتس_بلوت_ميثيلاتيون": "methylmap.plots.plot_methylation",
    "ميثيلماب_بلوتس_هتمل_اوتبوت": "methylmap.plots.html_output",
    "ميثيلماب_ديندرو_ماك_ديندرو": "methylmap.dendro.make_dendro",
    "ميثيلماب_ريجيون_ريجيون": "methylmap.region.Region",
    "ميثيلماب_ميثيلماب_بروسير_ينفورماتيون": "methylmap.methylmap.browser_information",
    "ميثيلماب_ميثيلماب_بروسيس_فيج": "methylmap.methylmap.process_fig",
    "ميثيلماب_ميثيلماب_جلب_ارجس": "methylmap.methylmap.get_args",
    "ميثيلماب_ميثيلماب_دك_ستور": "methylmap.methylmap.dcc_store",
    "ميثيلماب_ميثيلماب_فاليدات_ينبوت": "methylmap.methylmap.validate_input",
    "ميثيلماب_ميثيلماب_مود_فريق_بيانات": "methylmap.methylmap.mod_freq_data",
    "ميثيلماب_ميثيلماب_ميث_بروسير": "methylmap.methylmap.meth_browser",
    "ميثيلماب_ميثيلماب_مين": "methylmap.methylmap.main",
    "ميثيلماب_ميثيلماب_نافذة_ينبوت": "methylmap.methylmap.window_input",
    "ميثيلماب_ميثيلماب_ينبوت_بوكس": "methylmap.methylmap.input_box",
    "ميثيلماب_يمبورت_بيانات_اقرأ_مودس": "methylmap.import_data.read_mods",
    "ميثيلماب_يمبورت_بيانات_بارس_بام": "methylmap.import_data.parse_bam",
    "ميثيلماب_يمبورت_بيانات_بارس_مودفريكوينسيتابل": "methylmap.import_data.parse_modfrequencytable",
    "ميثيلماب_يمبورت_بيانات_بارس_نانوبوليش": "methylmap.import_data.parse_nanopolish",
    "ميثيلماب_يمبورت_بيانات_بارس_وفيرفيوتابل": "methylmap.import_data.parse_overviewtable",
    "ميثيلماب_يمبورت_بيانات_بروسيس_سينجل_ملف": "methylmap.import_data.process_single_file",
    "ميثيلماب_يمبورت_بيانات_بروسيس_مودكيت_تسف": "methylmap.import_data.process_modkit_tsv",
    "ميثيلماب_يمبورت_بيانات_تشيك_مودكيت": "methylmap.import_data.check_modkit",
    "ميثيلماب_يمبورت_بيانات_شغّل_مودكيت_بيليوب": "methylmap.import_data.run_modkit_pileup",
    "ميثيلماب_يمبورت_بيانات_ملف_سنيفير": "methylmap.import_data.file_sniffer",
    "ميثيلماب_يمبورت_بيانات_هل_بام_ملف": "methylmap.import_data.is_bam_file",
    "ميثيلماب_يمبورت_بيانات_هل_جز_ملف": "methylmap.import_data.is_gz_file",
    "ميثيلماب_يمبورت_بيانات_هل_كرام_ملف": "methylmap.import_data.is_cram_file",
}

METHYLMAP_CONSTS = {
}

IMPORT_MODULES = ['methylmap', 'methylmap.annotation', 'methylmap.dendro', 'methylmap.import_data', 'methylmap.methylmap', 'methylmap.plots', 'methylmap.process_1000Genomes', 'methylmap.region']
IMPORT_CHECK = r"(?<![\w.])(?:methylmap)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

METHYLMAP_HELP = [
    "# methylmap - مكتبة methylmap للغة APL",
]

_METHYLMAP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _methylmap_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in METHYLMAP_CONSTS:
        return METHYLMAP_CONSTS[word]
    if word in METHYLMAP_FUNCS:
        return METHYLMAP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def METHYLMAP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _METHYLMAP_TOKEN.sub(_methylmap_replace, text)
