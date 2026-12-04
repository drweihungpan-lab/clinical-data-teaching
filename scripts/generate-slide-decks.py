"""Generate editable, speaker-noted PowerPoint decks for the three lessons."""
from pathlib import Path
import csv

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "slides/powerpoint"
OUT.mkdir(parents=True, exist_ok=True)
W, H = 13.333, 7.5
NAVY = "13263D"
INK = "1D3144"
MUTED = "617286"
TEAL = "147D78"
MINT = "DDEFEA"
CORAL = "E77961"
GOLD = "E7B861"
PAPER = "F6F4EF"
WHITE = "FFFFFF"
PALE = "E9EDF1"
FONT = "Aptos"

SOURCES = {
    "fda_phases": "https://www.fda.gov/drugs/investigational-new-drug-application-ind/drug-development-and-review-definitions",
    "fda_gcp": "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/e6r3-good-clinical-practice-gcp",
    "ema": "https://www.ema.europa.eu/en/about-us/what-we-do/authorisation-medicines",
    "sln": "https://jamanetwork.com/journals/jama/fullarticle/2790912",
    "sdtm": "https://www.cdisc.org/standards/foundational/sdtm",
    "adam": "https://www.cdisc.org/standards/foundational/adam",
    "cdash": "https://www.cdisc.org/standards/foundational/cdash",
    "cdisc_about": "https://www.cdisc.org/about",
    "allucent_cdisc": "https://www.allucent.com/resources/blog/what-cdisc-and-what-are-cdisc-data-standards",
    "rentosertib": "https://www.nature.com/articles/s41591-025-03743-2",
    "dsp": "https://www.sumitomo-pharma.com/ir/library/presentation/assets/pdf/eir20220131.pdf",
    "ivdr": "https://eur-lex.europa.eu/eli/reg/2017/746/oj/eng",
    "gdpr": "https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng",
    "iso": "https://www.iso.org/standard/27001",
    "dataact": "https://eur-lex.europa.eu/eli/reg/2023/2854/oj/eng",
    "ema_device": "https://www.ema.europa.eu/en/human-regulatory-overview/medical-devices",
    "mdcg": "https://health.ec.europa.eu/system/files/2022-01/mdcg_2022-2_en.pdf",
    "fda_classify": "https://www.fda.gov/medical-devices/overview-device-regulation/classify-your-medical-device",
    "ide": "https://www.ecfr.gov/current/title-21/part-812",
    "imdrf_samd": "https://www.imdrf.org/documents/software-medical-device-possible-framework-risk-categorization-and-corresponding-considerations",
    "sanner": "https://www.sanner-group.com/insights/blog/a-guide-into-medical-device-classifications/",
    "greenlight": "https://www.greenlight.guru/blog/medical-device-clinical-trials",
    "eu_udi_class": "https://webgate.ec.europa.eu/udi-helpdesk/en/other-relevant-information/medical-device-classification.html",
    "mdcg_class": "https://health.ec.europa.eu/document/download/cbb19821-a517-4e13-bf87-fdc6ddd1782e_en?filename=mdcg_2021-24_en.pdf",
    "fda_efs": "https://www.fda.gov/media/81784/download",
    "replication": "https://www.nature.com/articles/483531a",
    "fda_preclinical": "https://www.fda.gov/patients/drug-development-process/step-2-preclinical-research",
    "ich_m3": "https://database.ich.org/sites/default/files/M3_R2__Guideline.pdf",
    "ind": "https://www.ecfr.gov/current/title-21/section-312.40",
    "eu_ctr": "https://eur-lex.europa.eu/eli/reg/2014/536/oj/eng",
    "bio_loa": "https://go.bio.org/rs/490-EHZ-999/images/ClinicalDevelopmentSuccessRates2011_2020.pdf",
    "fda_research": "https://www.fda.gov/patients/drug-development-process/step-3-clinical-research",
    "williams2015": "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0127242",
    "sun2022": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9293739/",
    "ich_e6": "https://admin.ich.org/sites/default/files/inline-files/ICH_E6%28R3%29_Step%204_Presentation_2025_0123.pdf",
    "angelini": "https://www.angelinipharma.com/media/snoplmrm/what-is-preclinical-research.pdf",
    "gwascat": "https://www.ebi.ac.uk/gwas/",
    "gtex": "https://gtexportal.org/home/",
    "opentargets": "https://platform.opentargets.org/",
    "minikel2024": "https://www.nature.com/articles/s41586-024-07316-0",
    "clarke2009": "https://doi.org/10.1056/NEJMoa0902604",
    "burgess2018": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6481553/",
    "alphafold3": "https://www.nature.com/articles/s41586-024-07487-w",
    "jackson2003": "https://www.nature.com/articles/nbt831",
    "sygnature": "https://www.sygnaturediscovery.com/blog/from-in-silico-to-in-vivo-keeping-ai-honest-in-drug-development/",
    "baell2010": "https://doi.org/10.1021/jm901137j",
    "ich_s7a": "https://database.ich.org/sites/default/files/S7A_Guideline.pdf",
    "fda_mrsd": "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/estimating-maximum-safe-starting-dose-initial-clinical-trials-therapeutics-adult-healthy-volunteers",
    "fda_oligo": "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/nonclinical-safety-assessment-oligonucleotide-based-therapeutics",
    "fda_phase0": "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/exploratory-ind-studies",
    "fda_software": "https://www.fda.gov/media/161196/download",
    "rsubmissions": "https://rconsortium.github.io/submissions-wg/",
    "pharmaverse": "https://pharmaverse.org/",
    "cytel2024": "https://cytel.com/perspectives/sas-vs-r-in-clinical-development/",
    "fda_rwe": "https://www.fda.gov/science-research/science-and-research-special-topics/real-world-evidence",
    "fda_prograf": "https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-new-use-transplant-drug-based-real-world-evidence",
    "fda_sentinel": "https://www.fda.gov/safety/fdas-sentinel-initiative",
    "hsieh2019": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6509937/",
    "nhgri_dogma": "https://www.genome.gov/genetics-glossary/Central-Dogma",
    "nhgri_snp": "https://www.genome.gov/genetics-glossary/Single-Nucleotide-Polymorphisms-SNPs",
    "nhgri_seq": "https://www.genome.gov/about-genomics/fact-sheets/DNA-Sequencing-Fact-Sheet",
    "nhgri_gwas": "https://www.genome.gov/about-genomics/fact-sheets/Genome-Wide-Association-Studies-Fact-Sheet",
    "uffelmann2021": "https://www.nature.com/articles/s43586-021-00056-9",
    "conesa2016": "https://doi.org/10.1186/s13059-016-0881-8",
    "gtex2020": "https://doi.org/10.1126/science.aaz1776",
    "boehm2022": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9123217/",
    "kronenberg2022": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9639807/",
    "maurano2012": "https://doi.org/10.1126/science.1222794",
    "nhgri_promoter": "https://www.genome.gov/genetics-glossary/Promoter",
    "santos2017": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6314433/",
    "hughes2011": "https://pmc.ncbi.nlm.nih.gov/articles/PMC3058157/",
    "zhang2025": "https://doi.org/10.1038/s41591-024-03434-4",
    "nicholls2023": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10463176/",
    "imdrf_n41": "https://www.imdrf.org/docs/imdrf/final/technical/imdrf-tech-170921-samd-n41-clinical-evaluation_1.pdf",
    "mdcg_sw": "https://health.ec.europa.eu/latest-updates/update-mdcg-2019-11-rev1-qualification-and-classification-software-regulation-eu-2017745-and-2025-06-17_en",
    "fda_pccp": "https://www.govinfo.gov/content/pkg/FR-2024-12-04/html/2024-28361.htm",
    "aiact": "https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng",
    "omnibus": "https://eur-lex.europa.eu/eli/reg/2026/1744/oj",
    "fda_xn": "https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMN/pmn.cfm?ID=K112605",
    "fda_xr": "https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K250943",
    "cfr_5220": "https://www.ecfr.gov/current/title-21/section-864.5220",
    "sysmex_xr": "https://www.sysmex.co.jp/en/news/2025/250626_03.html",
    "mdcg_ai": "https://health.ec.europa.eu/latest-updates/mdcg-2025-6-faq-interplay-between-medical-devices-regulation-vitro-diagnostic-medical-devices-2025-06-19_en",
}
SOURCE_LABELS = {
    "fda_phases": "FDA · drug development", "fda_gcp": "FDA · Good Clinical Practice",
    "ema": "EMA · medicine authorization", "sln": "Nissen et al. · JAMA 2022",
    "sdtm": "CDISC · SDTM", "adam": "CDISC · ADaM",
    "cdash": "CDISC · CDASH", "cdisc_about": "CDISC · about",
    "allucent_cdisc": "Allucent · CDISC standards guide",
    "rentosertib": "Nature Medicine · rentosertib phase 2a",
    "dsp": "Sumitomo Pharma · public disclosure", "ivdr": "EU In Vitro Diagnostic Regulation",
    "gdpr": "EU General Data Protection Regulation", "iso": "ISO/IEC 27001",
    "dataact": "EU Data Act", "ema_device": "EMA · medical devices",
    "mdcg": "European Commission · MDCG guidance",
    "fda_classify": "FDA · classify your medical device", "ide": "21 CFR 812",
    "imdrf_samd": "IMDRF SaMD N12 (2014)",
    "sanner": "Sanner/Gilero · device classification guide 2025",
    "eu_udi_class": "EU UDI Helpdesk · device classification", "mdcg_class": "MDCG 2021-24",
    "greenlight": "Greenlight Guru · device clinical trials 2026",
    "fda_efs": "FDA · early feasibility IDE guidance 2013",
    "replication": "Begley & Ellis · Nature 2012",
    "fda_preclinical": "FDA · preclinical research", "ich_m3": "ICH M3(R2)",
    "ind": "21 CFR 312.40", "eu_ctr": "EU Clinical Trials Regulation 536/2014",
    "ich_e6": "ICH E6(R3)", "bio_loa": "BIO/Informa/QLS 2021", "sun2022": "Sun et al. · Acta Pharm Sin B 2022", "williams2015": "Williams et al. · PLoS One 2015", "fda_research": "FDA · clinical research",
    "angelini": "Stages adapted from Angelini Pharma", "gwascat": "GWAS Catalog", "gtex": "GTEx",
    "opentargets": "Open Targets", "minikel2024": "Minikel et al. · Nature 2024",
    "clarke2009": "Clarke et al. · NEJM 2009", "burgess2018": "Burgess et al. · JAMA Cardiol 2018",
    "alphafold3": "Abramson et al. · Nature 2024", "jackson2003": "Jackson et al. · Nat Biotechnol 2003",
    "sygnature": "Sygnature Discovery", "baell2010": "Baell & Holloway · J Med Chem 2010",
    "ich_s7a": "ICH S7A", "fda_mrsd": "FDA · starting-dose guidance",
    "fda_oligo": "FDA · oligonucleotide draft guidance", "fda_phase0": "FDA · exploratory IND",
    "nhgri_dogma": "NHGRI · central dogma", "nhgri_snp": "NHGRI · SNPs", "nhgri_seq": "NHGRI · DNA sequencing",
    "nhgri_gwas": "NHGRI · GWAS", "uffelmann2021": "Uffelmann et al. · Nat Rev Methods Primers 2021",
    "conesa2016": "Conesa et al. · Genome Biology 2016", "gtex2020": "GTEx Consortium · Science 2020",
    "boehm2022": "Boehm & Zhou · CSBJ 2022 (redrawn)",
    "kronenberg2022": "Kronenberg et al. · Eur Heart J 2022", "maurano2012": "Maurano et al. · Science 2012",
    "nhgri_promoter": "NHGRI · promoter", "santos2017": "Santos et al. · Nat Rev Drug Discov 2017",
    "nicholls2023": "Nicholls et al. · JAMA 2023",
    "imdrf_n41": "IMDRF SaMD clinical evaluation N41 (2017)",
    "mdcg_sw": "MDCG 2019-11 Rev.1 (2025)", "fda_pccp": "FDA · PCCP final guidance 2024",
    "aiact": "EU AI Act 2024/1689", "omnibus": "Digital Omnibus on AI 2026/1744",
    "mdcg_ai": "MDCG 2025-6 / AIB 2025-1",
    "fda_xn": "FDA 510(k) K112605", "fda_xr": "FDA 510(k) K250943",
    "cfr_5220": "21 CFR 864.5220", "sysmex_xr": "Sysmex · XR-Series FDA clearance 2025",
    "hughes2011": "Hughes et al. · Br J Pharmacol 2011",
    "zhang2025": "Zhang et al. · Nat Med 2025",
    "fda_software": "FDA · statistical software statement 2015",
    "rsubmissions": "R Consortium · R Submissions WG", "pharmaverse": "pharmaverse",
    "cytel2024": "Cytel · SAS vs. R 2024",
    "fda_rwe": "FDA · real-world evidence", "fda_prograf": "FDA · Prograf RWE approval 2021",
    "fda_sentinel": "FDA · Sentinel", "hsieh2019": "Hsieh et al. · Clin Epidemiol 2019",
}

def rgb(hex_value):
    return RGBColor.from_string(hex_value)

def shape(slide, kind, x, y, w, h, fill, line=None, radius=False):
    obj = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    obj.fill.solid()
    obj.fill.fore_color.rgb = rgb(fill)
    obj.line.fill.background() if line is None else None
    if line:
        obj.line.color.rgb = rgb(line)
        obj.line.width = Pt(1)
    return obj

def textbox(slide, text, x, y, w, h, size=18, color=INK, bold=False,
            font=FONT, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, margin=0.02):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(margin)
    tf.vertical_anchor = valign
    p = tf.paragraphs[0]
    p.alignment = align
    p.space_after = Pt(0)
    run = p.add_run()
    run.text = text
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = rgb(color)
    return box

def add_notes(slide, notes, source_links=()):
    content = notes.strip()
    if source_links:
        content += "\n\nSources (open in browser):\n" + "\n".join(source_links)
    slide.notes_slide.notes_text_frame.text = content or "Teaching slide."

def source_caption(source):
    labels = [SOURCE_LABELS[key] for key in source.split(",") if key in SOURCE_LABELS]
    return "Source: " + " · ".join(labels) if labels else source

def new_slide(prs, title, section, num, total, source=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = rgb(PAPER)
    shape(slide, MSO_SHAPE.RECTANGLE, 0, 0, W, 0.09, TEAL)
    textbox(slide, section.upper(), 0.62, 0.34, 10, 0.25, 9, TEAL, True)
    textbox(slide, title, 0.62, 0.73, 12.0, 0.62, 28, NAVY, True)
    shape(slide, MSO_SHAPE.RECTANGLE, 0.62, 1.47, 0.63, 0.045, CORAL)
    shape(slide, MSO_SHAPE.RECTANGLE, 0, 7.17, W, 0.33, NAVY)
    textbox(slide, "CLINICAL DEVELOPMENT  •  STATISTICS MASTER'S", 0.64, 7.22, 8.4, 0.15, 8, WHITE, True)
    textbox(slide, f"{num:02d} / {total:02d}", 11.55, 7.20, 1.10, 0.18, 9, WHITE, True, align=PP_ALIGN.RIGHT)
    if source:
        textbox(slide, source, 0.65, 6.91, 12.0, 0.18, 8, MUTED)
    return slide

def card(slide, x, y, w, h, title, body, accent=TEAL, label=None, body_size=16):
    shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, WHITE)
    shape(slide, MSO_SHAPE.RECTANGLE, x, y + 0.12, 0.065, h - 0.24, accent)
    top = y + 0.22
    if label:
        textbox(slide, label.upper(), x + 0.24, top, w - 0.48, 0.22, 8, accent, True)
        top += 0.30
    textbox(slide, title, x + 0.24, top, w - 0.48, 0.42, 17, NAVY, True)
    textbox(slide, body, x + 0.24, top + 0.50, w - 0.48, h - (top - y) - 0.61, body_size, INK)

def bullet_list(slide, items, x=0.85, y=1.95, w=11.6, size=21, gap=0.86,
                color=INK, accent=TEAL):
    for i, item in enumerate(items):
        yy = y + i * gap
        shape(slide, MSO_SHAPE.OVAL, x, yy + 0.11, 0.17, 0.17, accent if i % 2 == 0 else CORAL)
        textbox(slide, item, x + 0.34, yy, w - 0.34, gap - 0.08, size, color)

def section_cover(prs, title, subtitle, session_no, duration, outcomes, case_line):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = rgb(NAVY)
    shape(slide, MSO_SHAPE.RECTANGLE, 0.7, 0.75, 0.12, 5.8, TEAL)
    shape(slide, MSO_SHAPE.OVAL, 10.0, -0.6, 4.6, 4.6, "1D394D")
    shape(slide, MSO_SHAPE.OVAL, 10.9, 4.2, 3.3, 3.3, "1A474B")
    textbox(slide, f"SESSION {session_no}   /   {duration}", 1.12, 0.88, 7.0, 0.3, 11, "76D0C2", True)
    textbox(slide, title, 1.10, 1.48, 10.9, 1.52, 36, WHITE, True)
    textbox(slide, subtitle, 1.13, 3.15, 10.0, 0.55, 19, "D8E4EA")
    shape(slide, MSO_SHAPE.RECTANGLE, 1.13, 4.05, 0.75, 0.055, CORAL)
    textbox(slide, "TODAY'S TAKEAWAY", 1.14, 4.35, 3.5, 0.25, 9, "76D0C2", True)
    textbox(slide, outcomes, 1.13, 4.72, 10.4, 0.66, 20, WHITE, True)
    textbox(slide, case_line, 1.14, 5.75, 10.8, 0.45, 12, "C8D5DC")
    textbox(slide, "DATA PROCESSING IN CLINICAL TRIALS  ·  MASTER'S LEVEL", 1.13, 7.0, 9.8, 0.2, 8, "C8D5DC", True)
    add_notes(slide, f"Open by stating the outcome: {outcomes}\n\nConnect to the course: {case_line}")

def agenda_slide(prs, title, items, section, number, total, notes=""):
    slide = new_slide(prs, title, section, number, total)
    left, top, usable, gap = 0.84, 1.93, 11.65, 0.59
    block = usable / len(items)
    for i, (time, label, desc) in enumerate(items):
        x = left + i * block
        shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, top, block - 0.12, 3.65, WHITE)
        shape(slide, MSO_SHAPE.RECTANGLE, x, top, block - 0.12, 0.09, TEAL if i != 1 else CORAL)
        textbox(slide, time, x + 0.18, top + 0.30, block - 0.42, 0.35, 13, TEAL, True)
        textbox(slide, label, x + 0.18, top + 0.85, block - 0.42, 0.72, 17 if len(items) <= 6 else 14, NAVY, True)
        textbox(slide, desc, x + 0.18, top + 1.78, block - 0.42, 1.5, 12, MUTED)
    add_notes(slide, notes or "Use this as a map, not a promise to spend equal time on every item.")
    return slide

def cards_slide(prs, title, cards, section, number, total, notes="", source="", cols=2):
    slide = new_slide(prs, title, section, number, total, source_caption(source))
    rows = (len(cards) + cols - 1) // cols
    gap_x, gap_y = 0.25, 0.24
    x0, y0, width, height = 0.72, 1.78, 11.9, 4.9
    cw = (width - gap_x * (cols - 1)) / cols
    ch = (height - gap_y * (rows - 1)) / rows
    colors = [TEAL, CORAL, GOLD, "4F78A3"]
    for i, entry in enumerate(cards):
        row, col = divmod(i, cols)
        x, y = x0 + col * (cw + gap_x), y0 + row * (ch + gap_y)
        card(slide, x, y, cw, ch, entry[0], entry[1], colors[i % len(colors)],
             label=entry[2] if len(entry) > 2 else None,
             body_size=14 if rows > 1 else 16)
    add_notes(slide, notes, [SOURCES[k] for k in source.split(",") if k in SOURCES])
    return slide

def scenario_slide(prs, title, story, questions, section, number, total, notes="", source=""):
    slide = new_slide(prs, title, section, number, total, source_caption(source))
    shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, 0.82, 1.85, 11.65, 2.35, WHITE)
    shape(slide, MSO_SHAPE.RECTANGLE, 0.82, 1.97, 0.08, 2.11, GOLD)
    textbox(slide, "AN INVENTED SCENARIO", 1.15, 2.05, 6.0, 0.25, 9, GOLD, True)
    textbox(slide, story, 1.15, 2.42, 11.0, 1.65, 22, NAVY)
    textbox(slide, "ASK THE ROOM", 0.85, 4.55, 6.0, 0.25, 9, CORAL, True)
    bullet_list(slide, questions, y=4.90, size=22, gap=0.72, color=NAVY, accent=CORAL)
    add_notes(slide, notes, [SOURCES[k] for k in source.split(",") if k in SOURCES])
    return slide

def two_column_slide(prs, title, columns, section, number, total, notes="", source="", footer=""):
    slide = new_slide(prs, title, section, number, total, source_caption(source))
    x0, top, gap = 0.72, 1.78, 0.30
    col_w = (11.9 - gap) / 2
    for i, (heading, question, items) in enumerate(columns):
        x = x0 + i * (col_w + gap)
        accent = TEAL if i == 0 else CORAL
        shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, top, col_w, 4.55, WHITE)
        shape(slide, MSO_SHAPE.RECTANGLE, x, top, col_w, 0.09, accent)
        textbox(slide, heading.upper(), x + 0.28, top + 0.26, col_w - 0.56, 0.28, 11, accent, True)
        textbox(slide, question, x + 0.28, top + 0.58, col_w - 0.56, 0.42, 19, NAVY, True)
        for j, (label, detail) in enumerate(items):
            yy = top + 1.22 + j * 0.80
            shape(slide, MSO_SHAPE.OVAL, x + 0.30, yy + 0.08, 0.15, 0.15, accent)
            textbox(slide, label, x + 0.58, yy, col_w - 0.86, 0.30, 15, NAVY, True)
            textbox(slide, detail, x + 0.58, yy + 0.31, col_w - 0.86, 0.42, 12, MUTED)
    if footer:
        textbox(slide, footer, 0.9, 6.45, 11.5, 0.35, 14, TEAL, True, align=PP_ALIGN.CENTER)
    add_notes(slide, notes, [SOURCES[k] for k in source.split(",") if k in SOURCES])
    return slide

def flow_slide(prs, title, stages, section, number, total, notes="", source="",
               tagline="A HANDOFF IS A CONVERSATION ABOUT PURPOSE, QUALITY, AND WHAT THE NEXT TEAM NEEDS.",
               summary=None):
    slide = new_slide(prs, title, section, number, total, source_caption(source))
    count = len(stages)
    x0, top, gap = 0.65, (2.05 if summary else 2.55), 0.14
    box_w = (12.0 - gap * (count - 1)) / count
    for i, (label, detail) in enumerate(stages):
        x = x0 + i * (box_w + gap)
        shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, top, box_w, 1.8,
              MINT if i % 2 == 0 else WHITE)
        textbox(slide, f"{i + 1:02d}", x + 0.16, top + 0.16, 0.45, 0.25, 10, TEAL, True)
        textbox(slide, label, x + 0.16, top + 0.55, box_w - 0.32, 0.52, 14, NAVY, True, align=PP_ALIGN.CENTER)
        textbox(slide, detail, x + 0.14, top + 1.14, box_w - 0.28, 0.50, 10, MUTED, align=PP_ALIGN.CENTER)
        if i < count - 1:
            textbox(slide, "›", x + box_w - 0.03, top + 0.72, gap + 0.08, 0.35, 20, CORAL, True, align=PP_ALIGN.CENTER)
    if summary:
        big, detail = summary
        shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x0, 4.15, 12.0, 1.05, NAVY)
        textbox(slide, big, x0 + 0.40, 4.25, 2.4, 0.85, 34, WHITE, True, valign=MSO_ANCHOR.MIDDLE)
        textbox(slide, detail, x0 + 2.85, 4.25, 8.9, 0.85, 18, "D8E4EA", True, valign=MSO_ANCHOR.MIDDLE)
    textbox(slide, tagline, 1.0, 5.65 if summary else 5.15, 11.3, 0.55, 17, TEAL, True, align=PP_ALIGN.CENTER)
    add_notes(slide, notes, [SOURCES[k] for k in source.split(",") if k in SOURCES])
    return slide

def table_slide(prs, title, headers, rows, section, number, total, notes="", source="", widths=None):
    slide = new_slide(prs, title, section, number, total, source_caption(source))
    x, y, w, h = 0.75, 1.88, 11.83, 4.85
    table = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(x), Inches(y), Inches(w), Inches(h)).table
    if widths:
        for col, value in zip(table.columns, widths):
            col.width = Inches(value)
    for ri in range(len(rows) + 1):
        for ci in range(len(headers)):
            cell = table.cell(ri, ci)
            cell.fill.solid()
            cell.fill.fore_color.rgb = rgb(NAVY if ri == 0 else (WHITE if ri % 2 else "E9EFED"))
            cell.margin_left = cell.margin_right = Inches(0.13)
            cell.margin_top = cell.margin_bottom = Inches(0.06)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.text = headers[ci] if ri == 0 else str(rows[ri - 1][ci])
            for p in cell.text_frame.paragraphs:
                p.font.name = FONT
                p.font.size = Pt(12 if len(headers) > 3 else 14)
                p.font.bold = ri == 0
                p.font.color.rgb = rgb(WHITE if ri == 0 else INK)
    add_notes(slide, notes, [SOURCES[k] for k in source.split(",") if k in SOURCES])
    return slide

def image_slide(prs, title, image, section, number, total, notes="", source=""):
    slide = new_slide(prs, title, section, number, total, source_caption(source))
    slide.shapes.add_picture(str(image), Inches(1.15), Inches(1.78), width=Inches(11.0))
    add_notes(slide, notes, [SOURCES[k] for k in source.split(",") if k in SOURCES])
    return slide

def bullets_slide(prs, title, items, section, number, total, notes="", source="", callout=None):
    slide = new_slide(prs, title, section, number, total, source_caption(source))
    count = len(items)
    bullet_list(slide, items, y=1.93, size=20 if count <= 4 else 18,
                gap=min(0.95, 4.55 / count))
    if callout:
        shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, 0.82, 5.95, 11.65, 0.61, MINT)
        textbox(slide, callout, 1.0, 6.10, 11.25, 0.32, 13, TEAL, True)
    add_notes(slide, notes, [SOURCES[k] for k in source.split(",") if k in SOURCES])
    return slide

def make_prs():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(W), Inches(H)
    prs.core_properties.author = "Clinical Data Teaching"
    prs.core_properties.subject = "Six-hour course for statistics master's students"
    prs.core_properties.keywords = "clinical trials, biostatistics, data science, synthetic teaching data"
    return prs

def synthetic_figure():
    path = ROOT / "slides/powerpoint/.lpa-synthetic-preview.png"
    with (ROOT / "tfl/lpa-figure-data.csv").open(newline="") as stream:
        records = list(csv.DictReader(stream))
    fig, ax = plt.subplots(figsize=(10.0, 4.15), layout="constrained")
    for arm, color in [("Placebo", "#617286"), ("Investigational A", "#147D78")]:
        rows = [row for row in records if row["ARM"] == arm]
        days = [int(row["DAY"]) for row in rows]
        means = [float(row["MEAN_LPA"]) for row in rows]
        ax.plot(days, means, marker="o", linewidth=2.5, markersize=7, color=color, label=arm)
        for row, day, value in zip(rows, days, means):
            ax.annotate(f'n={row["N_OBSERVED"]}', (day, value), xytext=(0, 9),
                        textcoords="offset points", ha="center", fontsize=8)
    ax.set(title="Observed Lp(a) in fictional EDU-LPA-001", xlabel="Study day",
           ylabel="Observed mean Lp(a), nmol/L")
    ax.set_xticks([1, 15, 30, 90])
    ax.set_ylim(0, 320)
    ax.grid(axis="y", alpha=0.2)
    ax.legend(frameon=False, loc="lower left")
    fig.savefig(path, dpi=190, facecolor="white")
    plt.close(fig)
    return path

def session1():
    prs = make_prs()
    T = 22
    section_cover(prs, "Data processing in\nclinical trials", "From a mouse-study discovery to evidence and a development decision",
                  1, "2 HOURS", "Understand the trial before analyzing its data.",
                  "Opening: an invented discovery. Real anchor: the published SLN360 phase 1 study. Synthetic records are a separate teaching example.")
    agenda_slide(prs, "A map for the next two hours", [
        ("00–13", "Opening", "A perfect discovery · two directions"),
        ("13–30", "Trial basics", "Protocol · endpoint · bias"),
        ("30–55", "Phases & odds", "Questions · success rates · failure"),
        ("55–65", "Break", "Ten minutes"),
        ("65–85", "Industry journey", "Paper → company → first patient"),
        ("85–105", "SLN360", "Read the actual study design"),
        ("105–120", "Synthesis", "Checks and open topics"),
    ], "Session 1", 2, T, "All blocks, including the break, fit inside 120 minutes. Welcome takes the first three minutes: survey themes and your own route into clinical development.")
    scenario_slide(prs, "A perfect discovery",
        "Dr. Lin, a respected university researcher, finds that blocking protein X stops disease Y in mice. "
        "The study is published in a top journal. Headlines: “Cure found.”",
        ["Could we give this to patients next month?",
         "What is missing between this paper and a clinical trial?"],
        "Opening scenario", 3, T,
        "This scenario is invented; it is not SLN360 or any real program. Read it aloud, then give pairs about three minutes "
        "to list everything that must happen before the first patient is dosed. Collect answers without correcting them. "
        "Push for the less obvious ones: Who pays? Who makes the drug? Will it work in another lab? Then reveal the next slide.")
    two_column_slide(prs, "Two directions: what's missing?", [
        ("Science", "Is it real, and is it safe?", [
            ("Reproducibility", "Will another lab get the same result?"),
            ("Biology", "Does the mouse model reflect the human disease?"),
            ("Safety", "What does it do to the rest of the body? What first dose?"),
            ("Evidence in people", "What to measure, and compared to what?"),
        ]),
        ("Business & operations", "Who pays, and can it get there?", [
            ("Funding", "Grant → patent → biotech → investors → pharma"),
            ("Market", "Unmet need, how many patients, competitors"),
            ("Manufacturing", "Who makes a consistent clinical batch?"),
            ("Permission to start", "Regulators, ethics review, sites"),
        ]),
    ], "Opening scenario", 4, T,
        "Sort each student answer into a column. Make the columns meet: manufacturing and permission to start depend on the "
        "science column's safety and quality data. Data questions sit under each science gap: small animal samples, effects that "
        "may be inflated or may not replicate, a mouse outcome that is not a human endpoint. One industry team reported confirming "
        "only 6 of 53 landmark preclinical cancer findings (Begley & Ellis 2012); present that as one team's experience, not a "
        "universal rate. Close: the first half answers the science column; after the break we follow the business column.",
        "replication", footer="FIRST HALF: THE SCIENCE COLUMN  ·  AFTER THE BREAK: THE BUSINESS COLUMN")
    cards_slide(prs, "A protocol is a shared plan", [
        ("WHO?", "Which people can answer the question?", "Population"),
        ("WHAT?", "Which intervention and comparison?", "Treatment"),
        ("WHEN?", "What is measured, and at which visits?", "Endpoints"),
        ("HOW?", "How will safety and evidence be assessed?", "Analysis"),
    ], "Trial foundations", 5, T, "A protocol links objectives, population, treatment, visits, and measurements. The statistical analysis plan makes analysis methods explicit. A model cannot recover an outcome the study never collected.", "fda_phases", cols=2)
    flow_slide(prs, "The endpoint connects medicine to statistics", [
        ("Clinical question", "What matters to patients?"),
        ("Biomarker", "Biological change"),
        ("Clinical outcome", "How patients feel, function, survive"),
        ("Decision", "What evidence is enough?"),
    ], "Trial foundations", 6, T,
       "An Lp(a) change is a biomarker result; a cardiovascular event is a different kind of outcome. Ask: if the marker changes, what else would you want to know? Discuss duration, safety, and the marker-to-outcome relationship. Point back to Dr. Lin: a mouse result is not a human endpoint.")
    cards_slide(prs, "Three ideas that make comparisons credible", [
        ("Randomization", "Balances measured and unmeasured factors in expectation; small trials can still look imbalanced.", "Fair comparison"),
        ("Blinding", "Reduces effects of knowing an assignment. It is not always feasible for every person or intervention.", "Bias control"),
        ("Safety review", "Participant welfare can change dose escalation or study continuation.", "Oversight"),
    ], "Trial foundations", 7, T, "These methods support interpretable comparisons; none replaces clinical judgment or careful measurement.")
    table_slide(prs, "Phases ask different questions", ["Phase", "Main question", "Typical size", "Evidence emphasis"], [
        ["I", "Can early human exposure be studied safely?", "20–100", "Close safety, dose and descriptive signals"],
        ["II", "Is there enough activity to choose what comes next?", "Up to several hundred", "Dose, endpoints, uncertainty, feasibility"],
        ["III", "Is the benefit–risk case adequate for the proposed use?", "300–3,000", "Planned comparisons; broader evidence"],
        ["IV", "What is learned in wider use?", "Several thousand", "Longer-term safety/effectiveness"],
    ], "Drug development", 8, T,
       "Typical sizes are FDA's broad illustrations (FDA 'Step 3: Clinical Research'). The actual sample size comes from the question, endpoint, expected effect, and power calculation; rare diseases can have far smaller trials and cardiovascular outcome trials far larger ones. These are common purposes, not rigid recipes. Phase I can include patients; never transfer the drug phase model mechanically to devices.", "fda_phases,fda_research", widths=[0.9, 4.0, 2.2, 4.7])
    flow_slide(prs, "How often does a candidate make it?", [
        ("52.0%", "Phase I \u2192 Phase II"),
        ("28.9%", "Phase II \u2192 Phase III \u00b7 biggest hurdle"),
        ("57.8%", "Phase III \u2192 submission"),
        ("90.6%", "Submission \u2192 FDA approval"),
    ], "Drug development", 9, T,
        "Rates: BIO/Informa/QLS analysis of 12,728 phase transitions, 2011\u20132020. "
        "Ask students to multiply: 0.520 \u00d7 0.289 \u00d7 0.578 \u00d7 0.906 \u2248 0.079. Compounding is the point. "
        "Statistics questions: the denominator is program\u2013indication transitions, not molecules or trials; which programs are in the database? "
        "Rates vary by disease area: hematology 23.9% overall, oncology 5.3%; biomarker-preselected programs 15.9%. Other analyses report different overall numbers. "
        "Then give pairs two minutes to write two reasons a program might stop. Sort a few aloud into the science and business columns from the opening. Do not reveal the next slides yet.",
        "bio_loa", tagline="WHY DO THE OTHER 12 STOP? WRITE DOWN TWO REASONS.",
        summary=("7.9%", "Overall success, Phase I → approval: about 1 in 13 candidates"))
    cards_slide(prs, "Why programs fail: the drug and the science", [
        ("Lack of efficacy", "The target or animal model did not translate to people; no meaningful benefit over control.", "40\u201350% of failures"),
        ("Unmanageable toxicity", "Off-target or organ harm; the benefit no longer outweighs the risk.", "~30% of failures"),
        ("Poor drug properties", "Too little exposure, fast clearance, does not reach the tissue; wrong dose chosen.", "10\u201315% of failures"),
    ], "Drug development \u00b7 why programs fail", 10, T,
        "Shares as summarized for 2010\u20132017 clinical trials by Sun et al. 2022; the remaining ~10% is commercial or strategic, covered on the next slide. "
        "Compare with the students' list. Lack of efficacy is the science column coming due: a mouse result that did not hold in humans. "
        "That is why phase II, the first real test of efficacy in patients, is the biggest hurdle. Toxicity often appears early, but rare or delayed harms may only surface in large or long trials.",
        "sun2022", cols=3)
    cards_slide(prs, "Why programs and trials fail: operations", [
        ("Money & strategy", "Funding runs out, the portfolio is reprioritized, a competitor gets there first.", "Business"),
        ("Statistical design", "Underpowered, an endpoint that misses the benefit, wrong population, unrealistic assumptions.", "Design"),
        ("Recruitment", "Too few eligible patients, criteria too strict, participants drop out.", "Leading cause of early stops"),
        ("Sites & execution", "Slow start-up, protocol deviations, missing or poor-quality data.", "Conduct"),
        ("Supply", "The clinical batch is delayed or fails quality checks.", "Manufacturing"),
    ], "Drug development \u00b7 why programs fail", 11, T,
        "These can stop a trial even when the drug might work, so a failure is not always evidence against the drug. "
        "Williams et al. 2015: of 905 terminated trials on ClinicalTrials.gov, 68% stopped for reasons other than accumulated trial data, and insufficient accrual led those (57%, 350 of 619). "
        "The denominator is terminated trials, not drug programs, so it cannot be added to the previous slide's shares; that difference is itself a statistics lesson. "
        "Stress the statistician's part: power, endpoint, eligibility, and realistic recruitment assumptions are decided before the first patient enrolls. Session 2 shows how real-world data can test recruitment feasibility.",
        "williams2015", cols=3)
    cards_slide(prs, "Development is a sequence of decisions", [
        ("CONTINUE", "Evidence supports asking the next question.", "Next study"),
        ("CHANGE", "Revise dose, population, measure, or plan.", "Adapt the program"),
        ("STOP", "Evidence, safety, or feasibility no longer supports continuation.", "End the program"),
    ], "Drug development", 12, T, "A decision is not itself an effect estimate. A small early study may justify more research without establishing clinical benefit.", cols=3)
    flow_slide(prs, "From paper to company", [
        ("University lab", "Grants fund the discovery"),
        ("Patent", "Tech-transfer office files"),
        ("Spin-out biotech", "Licenses the patent"),
        ("Investors", "Venture funding rounds"),
        ("Market check", "Need · patients · competitors"),
    ], "Industry journey · Dr. Lin", 13, T,
       "Publishing before filing a patent can damage patentability: Europe generally requires absolute novelty, while the US offers a limited grace period for an inventor's own disclosure. A practical hook, not legal training. "
       "Investors ask two things: is the science real (the left column) and could a product matter commercially. Keep the market check to two minutes: who needs it, how many people, what already exists. No pricing or reimbursement today. "
       "A biotech often has one focused program and limited cash, so every study is also a funding milestone. This is one common route; programs can also stay academic longer, license directly to pharma, or be funded by foundations or governments.",
       tagline="A BIOTECH TURNS A PAPER INTO A PROGRAM, AND EVERY STUDY BECOMES A FUNDING MILESTONE.")
    cards_slide(prs, "Getting ready for the first human", [
        ("Pick a candidate", "One specific molecule, not just “blocking protein X.”", "Drug"),
        ("Pharmacology & PK", "Does it reach the target in animals, and how long does it stay?", "Animal data"),
        ("GLP safety studies", "Toxicology, typically in two species for a small molecule; often run by a CRO.", "CRO"),
        ("Clinical batch", "Quality-controlled supply and CMC evidence; often made by a CDMO.", "CDMO"),
        ("Documents", "Investigator's brochure, first protocol, consent, starting-dose rationale.", "Paperwork"),
    ], "Industry journey · Dr. Lin", 14, T,
       "This is preclinical development. For a typical small molecule, repeated-dose toxicity studies in two species, one a non-rodent, generally support early trials (ICH M3(R2)); biologics follow a product-specific approach. "
       "CMC means chemistry, manufacturing, and controls: evidence that each batch is what it claims to be. The first human dose is chosen from animal safety and exposure data with a margin of caution. "
       "A small biotech rarely owns animal facilities or manufacturing plants, which is why CROs and CDMOs exist.",
       "fda_preclinical,ich_m3", cols=3)
    table_slide(prs, "The regulator's role at each stage · FDA example", ["Stage", "What FDA does", "Type of control"], [
        ["Entering humans (IND)", "Reviews preclinical, manufacturing, first protocol within 30 days", "Entry gate: silence after 30 days means go"],
        ["During every trial", "Receives expedited safety reports (7 or 15 days) and annual reports", "Ongoing watch: can place a clinical hold any time"],
        ["Phase 1 \u2192 2 \u2192 3", "Receives each new protocol; it may start once submitted and IRB-approved", "Veto, not approval: stops only for safety or clearly deficient design"],
        ["End-of-phase 2 meeting", "Advises on phase 3 design, endpoints, number of trials", "Advice: not binding, but ignoring it is risky"],
        ["Submission (NDA/BLA)", "Full review: re-analyzes data, inspects sites and factories", "Approval gate: approval or Complete Response Letter"],
    ], "Industry journey \u00b7 Dr. Lin", 15, T,
       "Many students assume the regulator approves each phase. In the US the default is go unless FDA says stop: a new protocol under an existing IND may begin once submitted to FDA and IRB-approved (21 CFR 312.30). "
       "Clinical hold: for safety, and for phase 2/3 when the protocol is clearly deficient in design (21 CFR 312.42). IND in effect 30 days after receipt unless held (312.40). Safety reports: 7 days fatal/life-threatening unexpected, 15 days other serious risks (312.32). "
       "Day-to-day monitoring is the sponsor's job; FDA inspects selected sites, mostly around submission. "
       "Why can a trial that met its SAP still get a Complete Response Letter? The SAP is the exam the sponsor wrote for itself; the regulator grades the whole case: robustness of the re-analysis, clinical meaningfulness, acceptable endpoint/population/dose, more than one adequate trial, safety database size, site and factory inspections. "
       "The regulator protects participants throughout; it does not guarantee the program will succeed.",
       "ind", widths=[2.4, 4.9, 4.5])
    table_slide(prs, "US and EU: who decides what?", ["Question", "United States", "European Union"], [
        ["Who authorizes a trial?", "FDA, through the IND", "Each member state concerned (authority + ethics committee) via CTIS; not EMA"],
        ["Each new trial authorized?", "No: runs under the IND unless FDA objects", "Yes: every trial needs explicit authorization"],
        ["Scientific advice", "FDA meetings (pre-IND, end-of-phase 2)", "EMA or national agencies; not binding"],
        ["Who approves the medicine?", "FDA approves the NDA/BLA", "EMA's CHMP gives an opinion; the European Commission decides"],
        ["If not approvable", "Complete Response Letter", "Negative CHMP opinion, or sponsor withdraws"],
    ], "Industry journey \u00b7 Dr. Lin", 16, T,
       "The EU is closer to the gate-at-every-trial picture students expect: under the Clinical Trials Regulation each trial is authorized before it starts. "
       "Part I (scientific) is assessed jointly by the member states concerned, led by a reporting member state; Part II (national: consent, site suitability, recruitment) by each member state, including ethics review. "
       "EMA does not authorize clinical trials. For marketing via the centralized route, EMA's committee assesses and the European Commission decides; national and decentralized routes also exist. "
       "Permission to start a trial is not approval to market a medicine. Compare; do not teach procedures or timelines.",
       "eu_ctr,ema", widths=[2.9, 4.0, 4.9])
    table_slide(prs, "Who carries it further?", ["Organization", "Where it appeared in Dr. Lin's journey", "Connection to data"], [
        ["Biotech", "Turned a paper into a program", "Concentrated assets, partnerships, trade-offs"],
        ["CRO", "Ran safety studies; later runs trials", "Operations, data management, programming"],
        ["CMO / CDMO", "Made the clinical batch", "Batch quality, consistency, CMC evidence"],
        ["Pharma", "Partners, licenses, or acquires, often after early human data", "Larger trials, portfolio, post-market data"],
    ], "Industry journey · Dr. Lin", 17, T,
       "A pharma partner brings money, development experience, and scale for later phases. Link back to the decisions slide: each phase result is also a business decision point. "
       "Company types overlap; this is an orientation model, not a rule based on size or software. Delegation does not erase sponsor oversight.",
       "ich_e6", widths=[2.2, 5.0, 4.6])
    flow_slide(prs, "A measurement crosses several hands", [
        ("Protocol", "Visit and procedure"), ("Site", "Collect specimen"),
        ("Laboratory", "Measure and report"), ("Data team", "Review and resolve"),
        ("Analysis", "Use for a planned question"),
    ], "Industry journey · first patient", 18, T, "Once the trial starts, sites turn plans into observations. A missing result could mean a missed visit, lost specimen, processing problem, or transfer issue. The source and reason matter; the statistician should not invent a value.", "fda_gcp")
    cards_slide(prs, "SLN360: read the study, not just the headline", [
        ("32", "Participants with elevated Lp(a), no known clinical cardiovascular disease.", "Population"),
        ("5 groups", "Placebo plus four single ascending active-dose cohorts.", "Actual design"),
        ("Primary", "Safety and tolerability; Lp(a) change was a secondary outcome.", "Question"),
        ("150 days", "Maximum follow-up for the biomarker measurement.", "Window"),
    ], "Published case · SLN360", 19, T,
       "This is the 2022 published phase 1 APOLLO study. Do not describe it as a generic two-arm confirmatory trial. Open the paper's participant table, adverse-event table, and Lp(a) figure. Never imply the invented EDU-LPA data are actual trial records.", "sln", cols=2)
    slide = table_slide(prs, "What changed in the published Lp(a) result?", ["Group", "Max median change from baseline"], [
        ["Placebo", "−10%"], ["SLN360 30 mg", "−46%"], ["SLN360 100 mg", "−86%"],
        ["SLN360 300 mg", "−96%"], ["SLN360 600 mg", "−98%"],
    ], "Published case · SLN360", 20, T,
       "Reported maximum median percentage change over follow-up in a 32-person phase 1 study. This dose-related biomarker result supports further study; it does not establish fewer cardiovascular events, approval, comprehensive safety, or clinical benefit. These are not treatment-effect estimates with uncertainty intervals.", "sln", widths=[4.3, 7.5])
    bullets_slide(prs, "Read the evidence at the right level", [
        "A published mouse study is a starting point, not permission to treat people.",
        "A biomarker response is not the same endpoint as a cardiovascular event.",
        "A small phase 1 study cannot characterize rare or delayed harms reliably.",
        "Published results are real; the teaching database is invented.",
        "A development decision uses evidence plus safety, feasibility, funding, and judgment.",
    ], "Session 1 · recap", 21, T, "Three oral checks: biomarker vs events; CRO vs sponsor oversight; Dr. Lin's paper vs first human trial (name one science gap and one business gap). Then assign the take-home exercise on the next slide.", "sln")
    cards_slide(prs, "Take-home: why did these trials stop?", [
        ("Search", "ClinicalTrials.gov \u00b7 one condition \u00b7 phase 2 or 3 \u00b7 status Terminated. Record the date and filters.", "Step 1"),
        ("Sort about 20 reasons", "Read each \u201cWhy Stopped\u201d reason: science, operations, or unclear.", "Step 2"),
        ("Count and compare", "Which group dominates? Compare with the published finding on early stops.", "Step 3"),
        ("Share in \u2264 5 slides", "Everyone prepares. Two presenters are picked at the start of session 2.", "Step 4"),
    ], "Session 1 \u00b7 take-home exercise", 22, T,
       "Every student completes this. Five slides at most: question and search; counts; one trial in detail; limitations of the Why Stopped field; takeaway and which role could have caught the problem. "
       "Good answers notice vague or blank reasons, that completed trials that missed their endpoint have no Why Stopped reason, and that one program decision can stop many trials. "
       "Full instructions are in presentations.md. Tell students you will pick two presenters at the start of session 2.",
       "williams2015", cols=2)
    prs.save(OUT / "session-1-clinical-trials.pptx")

def stage_map_slide(prs, title, stages, section, number, total, notes="", source=""):
    """Pipeline diagram: stage boxes, milestone gates between them, and role chips below."""
    slide = new_slide(prs, title, section, number, total, source_caption(source))
    count = len(stages)
    x0, top, gate_w = 0.65, 1.95, 0.62
    box_w = (12.0 - gate_w * (count - 1)) / count
    colors = [TEAL, CORAL, GOLD, MUTED]
    for i, (name, activities, milestone, roles) in enumerate(stages):
        x = x0 + i * (box_w + gate_w)
        accent = colors[i % len(colors)]
        faded = roles is None
        shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, top, box_w, 2.55, PALE if faded else WHITE)
        shape(slide, MSO_SHAPE.RECTANGLE, x, top, box_w, 0.09, accent)
        textbox(slide, f"STAGE {i + 1}" if not faded else "NEXT", x + 0.18, top + 0.24, box_w - 0.36, 0.22, 9, accent, True)
        textbox(slide, name, x + 0.18, top + 0.52, box_w - 0.36, 0.62, 16, NAVY, True)
        textbox(slide, activities, x + 0.18, top + 1.30, box_w - 0.36, 1.15, 11, MUTED)
        if milestone:
            gx = x + box_w
            shape(slide, MSO_SHAPE.CHEVRON, gx + 0.17, top + 1.02, 0.28, 0.42, CORAL)
            textbox(slide, milestone.upper(), gx + gate_w / 2 - 1.0, top + 2.72, 2.0, 0.45, 9, CORAL, True, align=PP_ALIGN.CENTER)
        if roles:
            textbox(slide, "WHO", x + 0.02, top + 3.42, box_w, 0.22, 9, accent, True)
            for j, role in enumerate(roles):
                yy = top + 3.72 + j * 0.42
                shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, yy, box_w, 0.34, MINT)
                textbox(slide, role, x + 0.14, yy + 0.05, box_w - 0.28, 0.25, 11, NAVY, True)
    add_notes(slide, notes, [SOURCES[k] for k in source.split(",") if k in SOURCES])
    return slide

def arrow(slide, x1, y1, x2, y2, color=NAVY, dashed=False):
    line = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    line.line.color.rgb = rgb(color)
    line.line.width = Pt(2)
    ln = line.line._get_or_add_ln()
    if dashed:
        ln.append(ln.makeelement(qn("a:prstDash"), {"val": "dash"}))
    ln.append(ln.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "med", "len": "med"}))
    return line

def primer_slide(prs, title, question, data_type, practice, section, number, total,
                 example_headers=None, example_rows=None, example_text=None, example_caption="",
                 notes="", source=""):
    """Bioinformatics primer: question / data type / statistics in practice + an invented example."""
    slide = new_slide(prs, title, section, number, total, source_caption(source))
    rows = [("QUESTION", question, TEAL), ("DATA TYPE", data_type, CORAL), ("STATISTICS IN PRACTICE", practice, GOLD)]
    for i, (label, body, accent) in enumerate(rows):
        y = 1.80 + i * 1.62
        shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, 0.72, y, 6.35, 1.45, WHITE)
        shape(slide, MSO_SHAPE.RECTANGLE, 0.72, y + 0.12, 0.065, 1.21, accent)
        textbox(slide, label, 0.98, y + 0.18, 5.9, 0.22, 9, accent, True)
        textbox(slide, body, 0.98, y + 0.48, 5.9, 0.90, 16, NAVY)
    x, y, w, h = 7.30, 1.80, 5.32, 4.69
    shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, MINT)
    textbox(slide, "INVENTED EXAMPLE · NOT REAL DATA", x + 0.25, y + 0.20, w - 0.5, 0.22, 9, TEAL, True)
    bottom = y + 0.55
    if example_rows:
        tbl_h = 0.42 * (len(example_rows) + 1)
        table = slide.shapes.add_table(len(example_rows) + 1, len(example_headers), Inches(x + 0.25), Inches(bottom),
                                       Inches(w - 0.5), Inches(tbl_h)).table
        for ri in range(len(example_rows) + 1):
            for ci in range(len(example_headers)):
                cell = table.cell(ri, ci)
                cell.fill.solid()
                cell.fill.fore_color.rgb = rgb(NAVY if ri == 0 else WHITE)
                cell.margin_left = cell.margin_right = Inches(0.08)
                cell.text = example_headers[ci] if ri == 0 else str(example_rows[ri - 1][ci])
                for para in cell.text_frame.paragraphs:
                    para.font.name = FONT
                    para.font.size = Pt(12)
                    para.font.bold = ri == 0
                    para.font.color.rgb = rgb(WHITE if ri == 0 else INK)
        bottom += tbl_h + 0.25
    if example_text:
        textbox(slide, example_text, x + 0.25, bottom, w - 0.5, 1.9, 13, NAVY, font="Courier New")
        bottom += 1.95
    if example_caption:
        textbox(slide, example_caption, x + 0.25, bottom, w - 0.5, y + h - bottom - 0.15, 13, TEAL, True)
    add_notes(slide, notes, [SOURCES[k] for k in source.split(",") if k in SOURCES])
    return slide

def mr_slide(prs, title, points, section, number, total, notes="", source=""):
    """Mendelian randomization causal diagram (redrawn) with plain-language conditions."""
    slide = new_slide(prs, title, section, number, total, source_caption(source))
    shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, 0.72, 1.80, 6.35, 4.69, WHITE)
    nodes = {
        "G": (0.95, 3.55, "Gene variant (SNP)", TEAL),
        "X": (3.05, 3.55, "Exposure: Lp(a) level", CORAL),
        "Y": (5.15, 3.55, "Outcome: heart disease", NAVY),
        "U": (4.10, 2.05, "Lifestyle, other confounders", GOLD),
    }
    bw, bh = 1.70, 0.95
    for key, (nx, ny, label, color) in nodes.items():
        shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, nx, ny, bw, bh, color)
        textbox(slide, label, nx + 0.08, ny + 0.12, bw - 0.16, bh - 0.24, 13, WHITE, True,
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    arrow(slide, 0.95 + bw, 3.55 + bh / 2, 3.05, 3.55 + bh / 2, TEAL)
    arrow(slide, 3.05 + bw, 3.55 + bh / 2, 5.15, 3.55 + bh / 2, NAVY)
    arrow(slide, 4.40, 2.05 + bh, 3.90, 3.55, GOLD)
    arrow(slide, 5.55, 2.05 + bh, 6.00, 3.55, GOLD)
    arrow(slide, 4.10, 2.30, 1.80, 3.55, MUTED, dashed=True)
    textbox(slide, "✕", 2.65, 2.62, 0.4, 0.4, 22, CORAL, True, align=PP_ALIGN.CENTER)
    textbox(slide, "Confounders cannot reach the gene: alleles are allocated at conception.",
            0.98, 5.00, 5.85, 0.9, 14, MUTED, True)
    textbox(slide, "IN PLAIN WORDS", 7.35, 1.85, 5.2, 0.25, 9, CORAL, True)
    bullet_list(slide, points, x=7.35, y=2.25, w=5.25, size=15, gap=0.86)
    add_notes(slide, notes, [SOURCES[k] for k in source.split(",") if k in SOURCES])
    return slide

def session2(figure):
    prs = make_prs()
    total = 34
    counter = iter(range(2, total + 1))
    n = lambda: next(counter)
    section_cover(prs, "Roles, biology\n& clinical data", "Who turns biology and observations into evidence, from the first target to the first patient?",
                  2, "2 HOURS", "Recognize the data roles, tasks, and handoffs from target identification to clinical results.",
                  "Before the break: early-stage roles and the biology of a real target, Lp(a). After the break: the clinical roles and data. The clinical dataset is invented.")
    agenda_slide(prs, "A map for the next two hours", [
        ("00–10", "Student talks", "Why trials stop · brief"),
        ("10–20", "Roles", "Pipeline map + early-stage roles"),
        ("20–68", "Before the trial", "Biology, bioinformatics, preclinical"),
        ("68–78", "Break", "Ten minutes"),
        ("78–98", "Clinical roles", "Four roles, tools + handoffs"),
        ("98–117", "Data → TFL + RWD", "CDISC; walkthrough; RWD"),
        ("117–120", "Synthesis", "Checks and topic choices"),
    ], "Session 2", n(), total, "Pick one or two students to present the ClinicalTrials.gov take-home exercise briefly, at most five slides. The Why Stopped field is real messy, partly missing data, which leads into today's data roles. Today we also go back one step: before any trial can stop, someone had to choose the target and the molecule, and that work is data work too.")
    two_column_slide(prs, "Roles along the pipeline", [
        ("Discovery → preclinical", "Genes, cells, molecules, animals", [
            ("Bioinformatician", "Turns genetic and omics data into target evidence"),
            ("Data scientist", "Models molecules, screens, and integrated data"),
            ("Nonclinical statistician", "Designs and analyzes lab and animal studies"),
        ]),
        ("Clinical trials", "Participants and patients", [
            ("Biostatistician", "Shapes the question and planned inference"),
            ("Data scientist", "Explores additional data and hypotheses"),
            ("Data manager", "Makes collected observations usable"),
            ("Statistical programmer", "Makes the analysis reproducible"),
        ]),
    ], "Professional roles", n(), total,
       "These are typical responsibilities, not impermeable boundaries. Titles and task allocation vary; tool choice does not define a profession. The data scientist appears in both columns on purpose: the same skills apply to molecules in discovery and to patient records in clinical development. The next slide covers the left column; the four clinical roles follow.",
       footer="Same evidence chain, different data: molecules and animals first, then patients.")
    cards_slide(prs, "Early-stage roles", [
        ("Bioinformatician", "Which genes or pathways drive the disease?\n\nProcessed omics data, target evidence, enrichment and network analyses.", "Target evidence"),
        ("Data scientist", "Which molecules should we make and test next?\n\nScreening rankings, property and ADMET predictions. Often titled computational chemist.", "Molecules + models"),
        ("Nonclinical statistician", "Is this lab or animal result real, and what dose is safe to start with?\n\nStudy designs, dose-response and toxicity analyses, assay validation.", "Lab + animal evidence"),
    ], "Professional roles", n(), total,
       "Titles vary more in discovery than in clinical development; teach the task, not the title. The nonclinical statistician is distinct from the clinical biostatistician: the units are animals, wells, plates, and batches, and the frameworks are GLP and ICH safety/quality guidelines rather than GCP. Many statistics graduates start in exactly these roles. Most early-stage roles hand off before the first patient is dosed.", cols=3)
    stage_map_slide(prs, "Before the trial · which stage would you work in?", [
        ("Target ID + validation", "Disease associations, in vitro/in vivo evidence, literature and competitor analysis", "Validated target", ["Bioinformatician", "Statistician"]),
        ("Hit → lead optimization", "In silico/in vitro screening, compound design and synthesis, efficacy, DMPK and safety assays", "Preclinical candidate", ["Data scientist", "Bioinformatician"]),
        ("Preclinical development", "Non-GLP/GLP safety and toxicity studies, advanced DMPK, CMC", "Clinical candidate → IND/CTA", ["Nonclinical statistician"]),
        ("Clinical development", "Phase I–IV: the clinical roles take over", None, None),
    ], "Before the trial", n(), total,
       "Stages adapted from Angelini Pharma's 'What is preclinical research?' infographic, redrawn. Each milestone is a decision gate: the program stops unless the evidence supports the next, more expensive stage. Take a quick show of hands: which stage would you want to work in, and why? Each needs a different kind of statistics. Connect to Session 1: Dr. Lin's mouse result sits inside stage 1, and everything here still has to happen before the first patient. Then follow one real target, Lp(a), through the stages.",
       "angelini")
    flow_slide(prs, "Biology in one slide", [
        ("DNA", "The instruction book; a gene is one instruction"),
        ("RNA", "A working copy of one gene"),
        ("Protein", "Built from the RNA; does the work in the cell"),
    ], "Before the trial · bioinformatics primer", n(), total,
       "This slide exists so the biology slides that follow make sense to students with no biology background. Analogy: DNA is the book, a gene is one recipe, RNA is a photocopy taken to the kitchen, the protein is the dish. A SNP is a one-letter spelling difference; most do nothing, some change the recipe or how often it is photocopied. Same book in every cell, but the liver and the brain read different pages: this sets up eQTL. For Lp(a): the LPA gene is read mainly in the liver, and people's LPA spelling largely determines their Lp(a) level.",
       "nhgri_dogma,nhgri_snp",
       tagline="EVERY CELL HAS THE SAME DNA; EACH TISSUE SWITCHES ON DIFFERENT GENES.",
       summary=("SNP", "A one-letter difference in DNA between people: the unit of genetic variation"))
    cards_slide(prs, "Lp(a) · the particle", [
        ("What it is", "An LDL-like cholesterol particle with an extra protein, apolipoprotein(a). Apo(a) is made only in liver cells.", "Structure"),
        ("Why it matters", "A cause of atherosclerotic heart disease and aortic valve stenosis.", "Risk"),
        ("Who has it", "About 1.4 billion people have elevated levels; levels vary by ancestry.", "Scale"),
        ("Why lifestyle barely helps", "More than 90% genetically determined: mostly fixed at birth.", "Genetics"),
    ], "Before the trial · biology", n(), total,
       "Apo(a) is the protein made from the LPA gene, exclusively in hepatocytes. Lp(a) carries oxidized phospholipids and has pro-inflammatory, pro-atherosclerotic properties. Lifestyle has minimal impact (one diet pattern shifts levels ~10-15%). Its resemblance to plasminogen once suggested a clotting role, but the 2022 consensus found no meaningful support for venous thrombosis; do not teach that. Statistical hook: a biomarker fixed at birth is ideal for genetic study. Source: Kronenberg et al., Eur Heart J 2022 (EAS consensus).",
       "kronenberg2022", cols=2)
    primer_slide(prs, "NGS · reading DNA and RNA",
       "How do we read someone's DNA, or which RNA a tissue is making?",
       "Millions of short \"reads\" (text such as ACGTTGCA…) matched to a reference genome.",
       "Quality control first: is each letter trustworthy, and is a difference a real SNP or an error?",
       "Before the trial · bioinformatics primer", n(), total,
       example_text="Reference  C T A G A C T\nRead 1     C T A G G C\nRead 2         A G G C T\nRead 3     C T A G A C\nRead 4         A G G C T",
       example_caption="Three of four reads show G where the reference has A → probably a real A/G SNP in this person, not a sequencing error.",
       notes="Next-generation sequencing reads millions of short fragments in parallel and made sequencing cheap enough for large studies (NHGRI). The output is text that must be aligned and checked before anything else: the bioinformatician's first job, and every later analysis inherits its quality. The same machines produce data for genotyping (DNA) and RNA-seq (RNA). Large GWAS often use cheaper genotyping arrays; mention only if asked.",
       source="nhgri_seq")
    flow_slide(prs, "Gene regulation · from SNP to expression", [
        ("Transcription factor", "A protein that turns genes up or down"),
        ("Promoter / enhancer", "DNA 'switch' regions near or far from the gene"),
        ("SNP in the switch", "Changes how well the factor binds"),
        ("Expression", "The gene makes more or less RNA"),
    ], "Before the trial · bioinformatics primer", n(), total,
       "Explains why the eQTL slide is needed. A genome-wide association study (GWAS) tests millions of SNPs, one at a time, for association with a disease or biomarker; a GWAS hit passes a very strict significance bar. It is an association, not a cause, and the nearest gene is not always responsible. Students assume a disease variant breaks a protein; usually it does not. About 93% of disease-associated GWAS variants are non-coding, concentrated in regulatory DNA (Maurano et al., Science 2012). They plausibly change how much of a gene is made, and in which tissue. Analogy: the SNP turns the volume knob rather than changing the song, perhaps in only one room. Consequence: linking a non-coding hit to a gene needs expression data from the right tissue, which is what an eQTL study provides.",
       "maurano2012,nhgri_promoter",
       tagline="A DISEASE VARIANT USUALLY CHANGES HOW MUCH OF A GENE IS MADE, NOT WHAT IS MADE.",
       summary=("~93%", "of disease-associated GWAS variants lie outside protein-coding DNA"))
    primer_slide(prs, "eQTL · linking a SNP to a gene's activity",
       "Does this SNP change how strongly a gene is switched on?",
       "Genotype and RNA-seq from the same people and the same tissue.",
       "Regress gene expression on genotype (0, 1, 2 copies).",
       "Before the trial · bioinformatics primer", n(), total,
       example_headers=["Genotype", "People", "Gene X reads (mean)"],
       example_rows=[("AA", 40, 210), ("AG", 45, 480), ("GG", 15, 760)],
       example_caption="More G copies, more Gene X activity → the SNP is an eQTL for Gene X. A GWAS hit that is also an eQTL points to which gene to target.",
       notes="An eQTL joins genotype (the same SNP data a GWAS uses) and gene expression measured by RNA-seq, which is NGS applied to RNA, counting how many reads come from each gene. Its practical value: it answers which gene a GWAS hit acts through. If a disease-associated SNP is also an eQTL for a nearby gene in a relevant tissue, that gene becomes a stronger target candidate. GTEx mapped eQTLs across dozens of tissues (GTEx Consortium, Science 2020); effects differ by tissue, so tissue choice is a data consideration. The same idea applies to proteins (pQTL). Keep it to the picture.",
       source="gtex2020")
    mr_slide(prs, "Mendelian randomization · from association to cause", [
        "Genes are allocated at conception, like a natural randomized trial.",
        "The variant must change the exposure.",
        "It must affect the outcome only through the exposure.",
        "It must not be linked to the confounders.",
        "Uses published GWAS results for exposure and outcome: no new patients needed.",
    ], "Before the trial · bioinformatics primer", n(), total,
       "MR is instrumental-variable analysis with genetic variants as instruments (Boehm and Zhou, CSBJ 2022; diagram redrawn, the review is CC BY-NC-ND). Keep it conceptual. If asked: with one SNP the estimate is the SNP-outcome effect divided by the SNP-exposure effect (Wald ratio); with many SNPs, ratios are combined by inverse-variance weighting (IVW). The 'only through the exposure' and 'no link to confounders' conditions cannot be tested directly; the main threat is pleiotropy, so analysts run sensitivity methods such as MR-Egger and weighted median. Most MR is two-sample, using different published GWAS. Variants inside the drug target's gene, as with LPA, make this drug-target MR. Next: a recap of data types, then the Lp(a) result.",
       "boehm2022")
    table_slide(prs, "Recap · target-identification data", ["Data", "Typical processing", "Question it helps answer"], [
        ("Human genetics (GWAS, biobanks)", "QC, association testing, fine-mapping, Mendelian randomization", "Does variation in this gene change disease risk?"),
        ("Expression atlases, RNA-seq", "Normalization, differential expression, tissue specificity", "Where and when is the gene expressed?"),
        ("Proteomics, metabolomics", "Batch correction, differential abundance, pathway/network analysis", "Is the protein or pathway altered in disease?"),
        ("CRISPR / RNAi screens", "Hit calling, false-discovery control", "What happens when the gene is switched off?"),
        ("Literature, patents, pipelines", "Text mining, curated databases", "Is the target new, and who else works on it?"),
    ], "Before the trial · stage 1", n(), total,
       "Recap of the primer: the first two rows build on the genetics and expression slides just shown; the others add proteins, cell screens, and literature. The bioinformatician's main territory. Name public resources: GWAS Catalog (genetic associations), GTEx (normal-tissue expression), Open Targets Platform (integrated target-disease evidence). Core statistical problems students already know: multiple testing across ~20,000 genes, batch effects, confounding, association versus cause. Why it is worth it: mechanisms with human genetic support had about 2.6 times the probability of clinical success (Minikel et al., Nature 2024), building on an earlier estimate of about 2x (Nelson et al., 2015). Retrospective and observational, not a guarantee for one target.",
       "gwascat,gtex,opentargets,minikel2024", widths=[3.3, 4.4, 4.13])
    flow_slide(prs, "Validating a real target · Lp(a)", [
        ("Observation", "High Lp(a), more heart attacks: cause or correlation?"),
        ("Genetics", "LPA variants raise Lp(a) and coronary risk"),
        ("Mendelian randomization", "Genes allocated at conception: a natural trial"),
        ("Design input", "How much lowering would matter?"),
    ], "Before the trial · stage 1", n(), total,
       "The worked example of drug-target MR, and the statistician's moment in discovery. Observational studies could not exclude confounding. LPA variants associated with higher Lp(a) were also associated with coronary disease (Clarke et al., NEJM 2009; Kamstrup et al., JAMA 2009). Alleles are allocated at conception, so they are less exposed to lifestyle confounding and reverse causation; key assumption: the variant affects disease only through Lp(a). Burgess et al. (JAMA Cardiology 2018): 10 mg/dL lower genetically predicted Lp(a) was associated with 5.8% lower CHD risk; reductions of about 100 mg/dL may be needed to match lowering LDL-C by 1 mmol/L. That is a trial-design input and one reason potent approaches such as siRNA attracted interest. SLN360 measured exactly this biomarker. Do not claim knowledge of Silence Therapeutics' internal target selection.",
       "clarke2009,burgess2018",
       tagline="A VALIDATED TARGET IS A CAUSAL CLAIM: GENETICS GAVE IT A NATURAL RANDOMIZED COMPARISON.",
       summary=("−5.8%", "CHD risk per 10 mg/dL lower genetically predicted Lp(a) · ~100 mg/dL lowering may be needed"))
    table_slide(prs, "What is a drug target, biologically?", ["Target type", "What a medicine does", "Example of the idea"], [
        ("Enzyme", "Blocks a protein that carries out a chemical reaction", "Statins block an enzyme that makes cholesterol"),
        ("Receptor or ion channel", "Blocks or activates a protein on the cell surface", "Many common tablets work this way"),
        ("Circulating protein or particle", "Stops it forming or helps remove it", "Lp(a) in the blood"),
        ("The gene's RNA message", "Reduces how much protein is made", "RNA medicines aimed at LPA"),
    ], "Before the trial · stage 2", n(), total,
       "Approved drugs act on about 667 human proteins in one comprehensive map, and about 70% of small-molecule drugs act through GPCRs, ion channels, kinases, and nuclear receptors (Santos et al., Nat Rev Drug Discov 2017). Lp(a) does not fit these classic shapes: it is a large particle in the blood. Two strategies followed: reduce how much apo(a) the liver makes (RNA medicines such as SLN360), or stop the particle assembling. Oral muvalaplin blocks the first contact between apo(a) and apoB-100 and lowered Lp(a) in an early randomized trial (Nicholls et al., JAMA 2023). 'Hard to drug' describes chemistry at a point in time, not a law of biology.",
       "santos2017,nicholls2023", widths=[3.1, 4.4, 4.33])
    two_column_slide(prs, "What is a lead, and why optimize it?", [
        ("What earns the name lead", "A starting point, not a medicine", [
            ("Real", "Activity confirmed in more than one assay"),
            ("Improvable", "Small structure changes shift activity predictably (SAR)"),
            ("No fatal flaw", "Nothing known that cannot be fixed"),
            ("Lead optimization", "Repeated rounds that fix weak properties without losing strong ones"),
        ]),
        ("Invented example", "Lead → candidate", [
            ("Potency (IC50)", "200 nM → 5 nM (lower is stronger)"),
            ("Selectivity", "30× → > 1,000× over a related protein"),
            ("Half-life in rat", "1 h → 6 h"),
            ("hERG signal", "Moderate → none at relevant exposure"),
        ]),
    ], "Before the trial · stage 2", n(), total,
       "Define the word before the methods: a lead is a molecule or chemical series that acts on the target and is judged worth months of chemistry to improve. The word is about a decision, not a fixed threshold (Hughes et al., Br J Pharmacol 2011): screening finds hits; hit-to-lead work narrows them to a few promising series (leads); lead optimization improves them until one meets the profile for preclinical development, the candidate. Criteria differ by company, target, and disease; the numbers are invented to show the direction of travel. Why a hit is not yet a lead: many hits are false positives or impossible to improve, so ask whether activity is real, whether there is a usable structure-activity relationship, and whether there is a known reason it would fail anyway. Why optimize: a typical lead is too weak, hits related proteins, is broken down too fast, or blocks hERG (dangerous heart rhythms). Each unfixed property becomes a reason to stop later, in animals or patients, which links back to Session 1's failure reasons. The statistical point: properties trade off (stronger binding often means more lipophilic, worse solubility and toxicity), so this is a multi-objective problem. Ask: if you could only improve one row, which would you choose, and what might you lose? For siRNA, the lead is an RNA sequence that silences the target; optimization adjusts sequence and chemistry for stability, liver delivery, and no off-target silencing. SLN360's own optimization history is not public.",
       "hughes2011",
       footer="Hit (active in a screen) → Lead (real, improvable) → Candidate (ready for preclinical)")
    bullets_slide(prs, "Designing the molecule · from hit to lead", [
        "Virtual screening: rank millions of compounds by predicted binding before making any.",
        "QSAR models: predict activity and properties from molecular structure.",
        "Structure prediction: model the target's 3D shape to see where a molecule could fit.",
        "ADMET prediction: flag absorption, metabolism, and toxicity problems early.",
    ], "Before the trial · stage 2", n(), total,
       "Where the data scientist (often titled computational chemist) contributes most. Lead optimization improves potency, selectivity, and drug-like properties at once: a multi-objective prediction problem. AlphaFold 3 extended structure prediction to complexes with ligands and nucleic acids (Abramson et al., Nature 2024). The list is mostly about small molecules; methods depend on modality. For siRNA, design means choosing sequences that silence the target and checking that partial 'seed' matches do not silence other genes (Jackson et al., Nature Biotechnology 2003). Do not describe how SLN360 itself was designed; that is not public.",
       "alphafold3,jackson2003",
       callout="For Lp(a), the modality was siRNA: design = choose sequences on the LPA mRNA + screen the transcriptome for off-targets.")
    flow_slide(prs, "From in silico to in vivo · testing predictions in the lab", [
        ("Design", "Models propose + rank"),
        ("Test in vitro", "Orthogonal assays: real hit?"),
        ("Structure", "X-ray, cryo-EM, NMR"),
        ("DMPK + safety", "Stability, permeability, hERG"),
        ("In vivo", "Exposure, efficacy, tolerability"),
        ("Learn", "Feed results back"),
    ], "Before the trial · stage 2", n(), total,
       "Framing adapted from Sygnature Discovery's blog on the design-make-test-learn (DMTL) cycle, a CRO's view. Its warnings are statistics problems students know: selective publication of actives = selection bias; lab-to-lab variability = batch effect; over-represented chemical series = non-representative training data, poor generalization to new chemistry; spurious patterns = overfitting. Assay-interference compounds are a classic false positive (Baell and Holloway, J Med Chem 2010), so hits must reproduce in an independent, orthogonal assay. Ask: what is the test set for a model that designs new molecules? The honest answer: the next round of lab experiments.",
       "sygnature,baell2010",
       tagline="MODELS PRODUCE HYPOTHESES, NOT PROOF.",
       summary=("Bias", "Selective publication · lab-to-lab variability · over-represented chemistry · overfitting"))
    two_column_slide(prs, "Preclinical development · the nonclinical statistician", [
        ("Preclinical work", "Before first-in-human", [
            ("GLP repeated-dose toxicity", "Usually two species for a typical small molecule"),
            ("Safety pharmacology", "Heart, lungs, nervous system"),
            ("DMPK and pharmacokinetics", "What the body does to the drug"),
            ("CMC", "Manufacturing, assay validation, stability"),
        ]),
        ("Nonclinical statistics", "Is it real, and what dose is safe?", [
            ("Study design", "Randomization of animals, group sizes"),
            ("Dose-response", "No-observed-adverse-effect level (NOAEL)"),
            ("Exposure modelling", "Input to the starting human dose"),
            ("Assay + stability analysis", "Validation, shelf life"),
        ]),
    ], "Before the trial · stage 3", n(), total,
       "Session 1 covered this stage from the business side; here we look at its data. Two-species repeated-dose toxicity and safety pharmacology support early trials (ICH M3(R2), ICH S7A), run under Good Laboratory Practice. One classical route to the first human dose: animal NOAEL → human-equivalent dose ÷ safety factor (FDA starting-dose guidance). Statistics question: is a NOAEL a good estimate, given it depends on the chosen doses and group sizes? Oligonucleotides such as siRNA have class-specific nonclinical considerations (FDA draft guidance, 2024). Phase 0 is optional: tiny non-therapeutic doses in a few people with a reduced preclinical package (FDA Exploratory IND Studies). Most programs, SLN360 included, go straight to Phase I. Handoff: the clinical roles take over from here.",
       "ich_m3,ich_s7a,fda_mrsd,fda_oligo,fda_phase0",
       footer="Gate: IND/CTA → first-in-human (optional Phase 0, usually Phase I) → SLN360 Phase 1")
    cards_slide(prs, "After the break · four clinical roles", [
        ("Biostatistician", "Shapes design and planned inference.", "Question + analysis"),
        ("Data scientist", "Explores patterns; uses RWD to inform design.", "Exploration + feasibility"),
        ("Data manager", "Makes collected observations complete and usable.", "Collection + queries"),
        ("Statistical programmer", "Implements and checks agreed specifications.", "Datasets + TFLs"),
    ], "Professional roles · clinical", n(), total, "After the break we reach the trial itself, and the four clinical roles take over from the early-stage roles. These are typical responsibilities; titles and task allocation vary, and tool choice does not define a profession.", cols=2)
    cards_slide(prs, "Design and inference meet exploration", [
        ("Biostatistics", "Start with the clinical question; plan endpoints, comparisons, analysis populations, and interpretation.", "Prespecified"),
        ("Data science", "Explore linked, observational, or multimodal data; estimate feasibility or develop hypotheses.", "Exploratory"),
        ("Shared work", "Either role can contribute to either task; agree the evidence standard and intended decision.", "Collaboration"),
    ], "Professional roles", n(), total, "Avoid the shorthand 'SAS versus Python.' The role describes the problem and responsibility, not the programming language.", cols=3)
    table_slide(prs, "The programmer's tools · SAS and R", ["", "SAS · proprietary, closed source", "R · open source"], [
        ("Cost", "Licence fees", "Free to use"),
        ("Support", "Vendor support, training, documentation", "Community forums, packages, in-house expertise"),
        ("Strengths", "Long regulatory track record, built-in clinical procedures, audit trails", "Flexible for new methods and graphics, large package ecosystem"),
        ("Watch-outs", "Less flexible for non-standard analyses", "Each package version must be validated and documented by the user"),
        ("Regulator", "FDA requires no specific software; document it and show it is reliable", "Many teams now use both"),
    ], "Professional roles · tools", n(), total,
       "Spend three to four minutes; these are the statistical programmer's everyday tools. Start with the myth 'FDA requires SAS.' It does not: FDA's 2015 statement says it does not require any specific software for statistical analyses. The submission must document the package, version, and build, and the software should be reliable, with its testing documented. SAS became the default through decades of use, validated company processes, and trained staff, not through a rule. Closed versus open source: with SAS the sponsor buys a licence and one vendor supports, tests, and documents the software. With R the code is free and readable, but the sponsor takes on more validation work: which packages and versions, and who checked them. Industry shares that burden: pharmaverse collects open-source R packages for clinical reporting, and in R Consortium Pilot 1 an industry working group sent FDA an R-based test submission in November 2021 and received FDA's final response in March 2022. Balanced view (Cytel, 2024): SAS offers proven reliability and formal support, R flexibility and lower cost, and many organizations combine them. The tool does not define the role; traceability and documented checks matter in either language. Ask: 'If your company switched from SAS to R tomorrow, what would QA ask you to show?' Expected: versions used, how they were validated, and that outputs can be reproduced.",
       "fda_software,rsubmissions,pharmaverse,cytel2024", widths=[1.9, 4.96, 4.97])
    cards_slide(prs, "What is CDISC?", [
        ("CDISC", "A global nonprofit that writes shared standards for clinical-research data.", "Who"),
        ("Why standards", "Same names and structures across studies and sponsors, so a reviewer can find data without learning each study.", "Purpose"),
        ("Regulators", "SDTM and ADaM are required for drug-study data submitted to FDA (US) and PMDA (Japan).", "Required"),
        ("CDASH", "Collect: a standard way to record data on the case report form.", "Collection"),
        ("SDTM", "Organize: collected data arranged into standard domains.", "Tabulation"),
        ("ADaM", "Analyze: analysis datasets built from SDTM, traceable back to it.", "Analysis"),
    ], "Data standards · CDISC", n(), total,
       "Spend two to three minutes. CDISC, the Clinical Data Interchange Standards Consortium, is a global nonprofit (founded 1997) whose mission is to make clinical-research data accessible, interoperable, and reusable. Before shared standards, every sponsor named and structured data its own way, so each submission had to be learned from scratch. A simple example: one study calls body weight 'weight', another 'WT'; a standard gives it one name everywhere. The three standards to remember follow the data: CDASH for collection, SDTM for organizing collected data into domains, ADaM for analysis datasets. CDASH is not mandated but strongly encouraged because it maps cleanly to SDTM. SDTM and ADaM are required standards for submissions to FDA and PMDA (for FDA: NDA, ANDA, and certain BLA submissions). Mention the rest by name only: SEND is the nonclinical (animal study) version of SDTM, so it links back to the preclinical part of today; Define-XML describes the datasets' variables for the reviewer; controlled terminology fixes the allowed values, e.g. how sex or units are coded; therapeutic-area user guides extend the standards for specific diseases. Ask: 'Which role cares most about each standard?' Expected: data manager for CDASH, statistical programmer for SDTM and ADaM, biostatistician for what ADaM must support.",
       "cdisc_about,cdash,sdtm,adam,allucent_cdisc", cols=3)
    table_slide(prs, "SDTM and ADaM · two jobs", ["", "SDTM · tabulation", "ADaM · analysis"], [
        ("Question", "What was collected?", "What does the planned analysis need?"),
        ("Structure", "Domains by topic: DM, AE, VS, LB; one row per observation", "Analysis datasets: ADSL one row per participant; ADLB one row per lab result per visit"),
        ("Contents", "Collected values, standard names, controlled terminology; few derivations", "Derived variables: baseline, change from baseline, population flags"),
        ("Built from", "CRF, lab, and other source data (CDASH helps)", "SDTM, with traceability back to it"),
        ("Supports", "Reviewing individual records, listings", "Tables and figures in the TFLs"),
        ("Our files", "dm.csv, ae.csv, vs.csv, lb.csv", "adsl-teaching.csv, adlb-teaching.csv"),
    ], "Data standards · SDTM vs ADaM", n(), total,
       "Spend two to three minutes. SDTM answers 'what was collected?': it organizes collected data into domains, each a topic such as demographics (DM), adverse events (AE), vital signs (VS), or lab results (LB). Values stay close to what was recorded, with standard variable names and controlled terminology, so a reviewer can find data with little study-specific knowledge. ADaM answers 'what does the analysis need?': it builds analysis datasets from SDTM, adding derived values such as baseline, change from baseline, and population flags, so that tables and figures can be produced, replicated, and reviewed. ADSL is the one-row-per-participant subject-level dataset; most other ADaM datasets follow the Basic Data Structure (one row per participant, parameter, and time point) or the occurrence structure used for events. Traceability is the key word: every analysis value must be traceable back to SDTM, and SDTM back to the source. Point to our files: the SDTM-style CSVs and the two small analysis files. Example from adlb-teaching.csv: AVAL is the value, BASE the baseline, CHG the change. Ask: 'Where would you add change from baseline in Lp(a), in SDTM LB or in ADaM ADLB?' Expected: ADaM; it is a derivation for the analysis, not a collected value. Our CSVs are simplified teaching files, not standards-conformant datasets.",
       "sdtm,adam,allucent_cdisc", widths=[1.9, 4.96, 4.97])
    flow_slide(prs, "The data journey", [
        ("Question", "What must be learned?"), ("Design", "Protocol + collection"),
        ("Observations", "What happened?"), ("SDTM", "Standardized records"),
        ("Analysis data", "Planned inputs"), ("TFLs", "Communicate results"),
        ("Decision", "What next?"),
    ], "Clinical-data workflow", n(), total, "This is the purpose chain. The lecture does not teach data mapping or variable derivation.", "sdtm,adam")
    cards_slide(prs, "What do the domains help us recognize?", [
        ("DM", "Who took part?", "Participants"), ("AE", "What events were recorded?", "Safety"),
        ("VS", "What vital signs were measured?", "Observations"),
        ("LB", "What lab results were collected?", "Laboratory"),
    ], "Conceptual data example", n(), total, "Open two or three CSV rows. Follow USUBJID across domains. These are simplified SDTM-style teaching files, not standards-conformant submission datasets.", cols=4)
    cards_slide(prs, "One data point · four different jobs", [
        ("Site / lab", "Was the sample collected and processed?", "Find the source"),
        ("Data manager", "Is the observation present and reconciled?", "Coordinate query"),
        ("Programmer", "How is status represented in the agreed output?", "Implement rule"),
        ("Biostatistician", "Could missingness affect the analysis or conclusion?", "Assess impact"),
    ], "Instructor-led scenario", n(), total, "Use the unavailable synthetic day-30 result for EDU-LPA-007. A blank is not zero. Leave the record missing if no valid measurement can be recovered. Clinical operations/CRA support site follow-up; QA and RA are not automatically called for every query.", cols=2)
    image_slide(prs, "An invented teaching figure · not SLN360", figure, "Synthetic TFL · EDU-LPA-001", n(), total,
        "The fictional two-arm study has 24 participants. Values are invented and not calibrated to SLN360. The observed day-30 active-arm denominator is 11 after one unavailable lab result. This descriptive mean uses available observations: no imputation, confidence intervals, or causal treatment-effect claim. Ask students what the changing denominator tells them.")
    cards_slide(prs, "A table, a figure, and a listing answer different needs", [
        ("Baseline table", "Who is represented? Read the columns and summaries.", "Describe"),
        ("Safety table", "How many participants had an event? How many event records?", "Count carefully"),
        ("Biomarker figure", "What pattern appears over time—and with what denominator?", "See trajectory"),
        ("Patient listing", "Which individual record needs review? Is the value missing?", "Inspect detail"),
    ], "TFLs", n(), total, "Use tfl/examples.md. The event table distinguishes participants from records. The listing is selected illustration, not full study output.", cols=2)
    cards_slide(prs, "What counts as real-world data?", [
        ("Health records (EHR)", "Diagnoses, lab results, and notes from routine hospital care.", "Clinical detail"),
        ("Claims / insurance", "Billed diagnoses, procedures, and prescriptions, e.g. Taiwan's NHI database.", "Whole-population"),
        ("Registries", "Disease or product registries, e.g. cancer or transplant registries.", "Defined cohorts"),
        ("Digital health", "Wearables, apps, and home devices used in daily life.", "Patient-generated"),
        ("Not RWD", "Data collected under a trial protocol: CRFs, protocol visits, central labs.", "Trial data"),
        ("RWD → RWE", "Evidence comes from analysing RWD for a question, not from the data alone.", "Evidence"),
    ], "Real-world data", n(), total,
       "Spend two minutes. FDA defines RWD as data on patient health status or the delivery of health care, routinely collected from a variety of sources: electronic health records, medical claims, product or disease registries, and digital health technologies. RWE is the clinical evidence about the use and potential benefits or risks of a medical product derived from analysis of RWD. The key word is routinely: the data were collected for care, billing, or monitoring, not to answer our study question. That is why trial CRF data are not RWD. Ask: 'Which of these sources would record an Lp(a) result?' Expected: the EHR or lab system; a claims database records that the test was billed, not its value.",
       "fda_rwe", cols=3)
    two_column_slide(prs, "Taiwan's NHI database · a national RWD source", [
        ("Strengths", "Why researchers use it", [
            ("Almost everyone", "Single-payer NHI since 1995; up to 99.99% of residents enrolled."),
            ("Long follow-up", "Outpatient, inpatient, and pharmacy claims over many years."),
            ("Linkable", "Can be linked to other MOHW data, e.g. death and cancer registries."),
            ("Real practice", "Shows how drugs are actually prescribed and used."),
        ]),
        ("Limits", "What claims cannot tell you", [
            ("Billing codes", "A diagnosis code is recorded for payment, not verified for research."),
            ("No values", "No lab results, BMI, or smoking in the claims themselves."),
            ("Code changes", "ICD-9-CM before 2016, ICD-10 after: definitions must bridge."),
            ("Controlled access", "De-identified, on-site analysis at HWDC, after an approved application."),
        ]),
    ], "Real-world data · Taiwan", n(), total,
       "Answer the question 'Is Taiwan's national health record RWD?' Yes. The National Health Insurance Research Database (NHIRD) is claims data, one of the RWD sources in FDA's definition. Taiwan launched single-payer, mandatory National Health Insurance on 1 March 1995, and up to 99.99% of the population is enrolled, so the database covers almost the whole country. It holds beneficiary registries, ambulatory and inpatient claims and orders, and prescriptions dispensed at pharmacies. The patient-facing view of the same NHI records (My Health Bank) is RWD too, but research uses the de-identified research database. Limits: codes are recorded for reimbursement, so a diagnosis code needs validation; lab values, BMI, and smoking are not in the claims and need linkage to other Ministry of Health and Welfare data; coding switched from ICD-9-CM to ICD-10 in 2016. Since November 2015, researchers analyse the data on site at a Health and Welfare Data Center, cannot take out individual-level data, and have results reviewed before release. For our case: the NHIRD could count patients with a cardiovascular diagnosis, but not who has high Lp(a).",
       "hsieh2019,fda_rwe")
    table_slide(prs, "How RWD relates to clinical trials", ["When", "What RWD can do", "Example"], [
        ("Before the trial", "Count potentially eligible patients, describe natural history, set realistic recruitment and event-rate assumptions", "How many patients with prior heart attack had an Lp(a) test?"),
        ("During the trial", "Supply data in pragmatic trials; in rare diseases, an external comparison when randomizing is not feasible", "Trial outcomes collected from routine health records"),
        ("After approval", "Monitor safety in many more patients, over longer time, than the trial included", "FDA Sentinel: national post-market safety system"),
        ("New indication", "Support a regulatory decision when the evidence is fit for purpose", "Prograf (tacrolimus) in lung transplant, 2021, using the SRTR transplant registry"),
        ("The limit", "No randomization: confounding and missing data can bias comparisons", "RWD complements the RCT; it does not automatically replace it"),
    ], "Real-world data · trials", n(), total,
       "Spend three minutes. The randomized trial answers whether the treatment causes the effect under controlled conditions. RWD shows what happens in routine care, before, during, and after the trial. Before: feasibility and design assumptions, which the next slide develops. During: pragmatic trials can collect outcomes from routine records; external controls built from RWD are mainly considered when randomization is not feasible, such as rare diseases, and need careful comparability. After approval: FDA's Sentinel system monitors the safety of FDA-regulated medical products, including drugs, vaccines, biologics, and devices, across a large distributed database. Regulatory example: in 2021 FDA approved Prograf (tacrolimus) to prevent organ rejection in lung transplant patients, supported by a non-interventional study using the US Scientific Registry of Transplant Recipients, supplemented by death data. Ask: 'Why could the registry be enough here, but not for a new drug like SLN360?' Expected: tacrolimus was already widely used in lung transplant care with outcomes recorded in a national registry; a new drug has no routine-care use to observe yet.",
       "fda_prograf,fda_sentinel,fda_rwe", widths=[2.2, 5.0, 4.63])
    flow_slide(prs, "RWD can inform recruitment feasibility", [
        ("Eligibility", "State the clinical criteria"),
        ("Data source", "Check coding + coverage"),
        ("Potentially eligible", "Estimate who might qualify"),
        ("Recruitability", "Validate with sites + patients"),
    ], "Real-world data", n(), total, "A database count is not a recruitable population. Missing measurements, geography, consent, criteria, and competing studies all matter. The numbers in this classroom example are hypothetical.")
    cards_slide(prs, "Three open topics for next session", [
        ("01 · MISSING LAB", "Which teams find the source and assess analysis impact?", "Volunteer"),
        ("02 · GENETICS", "How did GWAS and MR support Lp(a), and how can genetic evidence mislead?", "Volunteer"),
        ("03 · RWD", "What separates eligible counts from recruitment feasibility?", "Volunteer"),
    ], "Session 2 · student topics", n(), total, "One 5–10-minute speaker per topic. The final session offers optional follow-up topics, not a fourth meeting.", cols=3)
    cards_slide(prs, "Take-home: where can AI help drug development?", [
        ("Read", "Zhang et al., \u201cArtificial intelligence in drug development,\u201d Nature Medicine 2025.", "Step 1"),
        ("Choose one stage", "Target, discovery, preclinical, clinical trials, or post-market. Pick one problem AI could improve.", "Step 2"),
        ("Make 5 slides", "Problem today \u00b7 the AI idea \u00b7 data it needs \u00b7 limits and risks \u00b7 who checks it.", "Step 3"),
        ("Office hour", "Wed 2 Dec, 10:00\u201312:00: coffee and your short presentation. Can't come? Book another time with me.", "Step 4"),
    ], "Session 2 \u00b7 take-home exercise", n(), total,
       "Every student completes this. The review covers AI across the whole pipeline: target identification, drug discovery, preclinical and clinical studies, and post-market surveillance, then discusses challenges. "
       "Students pick one part and argue how AI could improve it, in five slides: (1) the problem in that stage today; (2) the AI idea and what it would change; (3) the data it needs and where that data comes from; (4) limits and risks, such as bias, missing data, or a prediction that still needs an experiment; (5) which role checks or uses the output. "
       "Link back to today: the bioinformatics, design, and RWD slides all show where data work happens. "
       "Presentations happen over coffee at the office hour on Wednesday 2 December, 10:00\u201312:00; students who cannot attend arrange another appointment. Full instructions are in presentations.md.",
       "zhang2025", cols=2)
    assert next(counter, None) is None, "Session 2 slide count does not match total"
    prs.save(OUT / "session-2-roles-biology-data.pptx")

def session3():
    prs = make_prs()
    total = 22
    counter = iter(range(3, total + 1))
    n = lambda: next(counter)
    section_cover(prs, "Devices, AI software &\nthe EU data context", "From an invented machine to an AI model on its measurement: classes, evidence, privacy, security, AI, access",
                  3, "2 HOURS", "Explain how a device and AI software reach the market, and name the collaborators they require.",
                  "The fictional CardioLab Connect diagnostic product is separate from the real SLN360 study.")
    agenda_slide(prs, "A map for the final two hours", [
        ("00–50", "AI presentations", "Five students · up to 10 min each"),
        ("50–60", "Break", "Ten minutes"),
        ("60–75", "Question 1", "A new machine's route to market"),
        ("75–87", "Question 2", "AI software on the measurement"),
        ("87–110", "Regulations", "GDPR · ISMS · AI Act · Data Act"),
        ("110–120", "Close", "Checks + post-class survey"),
    ], "Session 3", 2, total)
    cards_slide(prs, "Five AI presentations", [
        ("Who", "Five students picked at random from everyone's AI take-home exercise.", "Speakers"),
        ("How long", "Up to 10 minutes each, including one or two questions. Timer on.", "Timing"),
        ("Listen for", "Any AI output that would inform a decision about one patient.", "Bridge to Question 2"),
    ], "Session 3 · student presentations", n(), total,
       "Pick five students at random. Keep a visible timer so the block ends at 50 minutes. Give brief constructive feedback; presentations are ungraded. Note any AI idea that produces a patient-level output such as a risk score: come back to it at Question 2, where the same idea becomes regulated software.",
       "zhang2025", cols=3)
    scenario_slide(prs, "Question 1 · I invented a better machine",
        "An inventor builds a laboratory machine that detects Lp(a) in blood better than current tests. How does it get to market?",
        ["Is this a drug trial? What would the study even test?",
         "What must you say about the product before any study starts?",
         "Who decides which route it takes?"],
        "Question 1 · ask before answering", n(), total,
        "Show only the question and take two or three minutes of ideas. Draw out two points. (1) A drug trial asks about the effects of an intervention; a diagnostic makes a measurement claim, and the claim sets the evidence question. A concentration result is not evidence of predicting events or selecting drug responders. (2) Intended use comes first: what is measured, in which specimen, in whom, in which setting, who uses the result for what decision, and against which comparator. 'Detects blood better' is not yet a claim.",
        "ivdr")
    table_slide(prs, "A new device: classify before designing studies", ["FDA class", "Risk", "Examples", "Controls"], [
        ("I", "Lowest", "Bandages, handheld surgical instruments", "General controls"),
        ("II", "Moderate", "CT scanners, catheters, infusion pumps", "General + special controls"),
        ("III", "Highest", "Pacemakers, orthopedic implants, heart valves", "General controls + premarket approval"),
    ], "Question 1 · a better blood test", n(), total,
       "There is no Phase I–III: intended use sets the class, and the class sets the submission and evidence. FDA has classified about 1,700 generic device types into 16 panels; regulations in 21 CFR 862–892 give the class and product code. A machine testing blood samples is an IVD. If no predicate fits and risk is low to moderate, De Novo is the alternative; a 513(g) request asks FDA for its view. Do not assign the fictional device a class. An industry guide estimates about 47% of devices are Class I, 43% Class II, and 10% Class III.",
       "fda_classify,sanner", widths=[1.6, 1.8, 4.83, 3.6])
    table_slide(prs, "FDA and EU: same idea, different classes", ["Risk", "US FDA", "EU MDR (most devices)", "EU IVDR (tests on samples)"], [
        ("Lowest", "Class I", "Class I (Is sterile · Im measuring · Ir reusable)", "Class A"),
        ("Low to medium", "Class II", "Class IIa", "Class B"),
        ("Medium to high", "Class II", "Class IIb", "Class C"),
        ("Highest", "Class III", "Class III", "Class D"),
        ("Who decides", "FDA clears (510(k), De Novo) or approves (PMA)", "Manufacturer applies Annex VIII rules; notified body except plain class I", "Notified body except non-sterile class A"),
    ], "Question 1 · a better blood test", n(), total,
       "Approximate alignment for teaching, not an official equivalence: the same product can land in different classes. EU MDR class IIa refers mainly to devices in the body short term and IIb to 30 days or longer; invasiveness and duration drive the rules. The blood-test machine is an IVD, so in the EU it uses IVDR classes A–D, not MDR classes. A notified body is a designated conformity-assessment organization, not a government agency like FDA. Keep this brisk: both systems are risk-based and intended purpose decides the class.",
       "eu_udi_class,mdcg_class,ivdr", widths=[1.9, 2.9, 3.7, 3.33])
    table_slide(prs, "A real example: Sysmex XN and XR blood analyzers", ["", "XN-Series", "XR-Series (successor)"], [
        ("What it does", "Complete blood count + white-cell differential from whole blood", "Same, next generation"),
        ("On the market", "Since the early 2010s", "Europe and Japan 2023 · US clearance June 2025"),
        ("US FDA", "Class II · 21 CFR 864.5220 (GKZ) · 510(k) K112605", "Class II · same code · K250943, K251371 · XN-Series as predicate"),
        ("EU IVDR", "Analyzer Class A (Rule 5) · reagents + controls classified separately", "Same logic"),
        ("Takeaway", "FDA: the cell counter as a whole is Class II", "IVDR: instrument Class A; risk sits in reagents and assays"),
    ], "Question 1 · a real analyzer", n(), total,
       "Real, cleared products, used because their records are public; the course's own device case stays fictional. (1) Predicate chain: the XR-Series reached the US market by substantial equivalence to the XN-Series, not a new clinical trial; evidence was mainly analytical performance and method comparison. (2) The systems slice risk differently: FDA regulates the automated differential cell counter as one Class II device type with special controls; the IVDR classifies each product, so the instrument is Class A under Rule 5(b), a plain diluent can be Class A (Rule 5(a)), and a reagent or control tied to a measurement typically falls to Rule 6, Class B, needing a notified body. Non-sterile Class A instruments are self-declared. (3) Contrast: a test for HIV in donated blood is Class D. Check the EU declaration of conformity or EUDAMED for a product's actual class.",
       "fda_xn,fda_xr,cfr_5220,sysmex_xr,ivdr", widths=[2.2, 4.8, 4.83])
    table_slide(prs, "Device evidence: analytical, then clinical", ["Step", "Question", "Typical statistical work"], [
        ("Pre-Submission", "Will FDA accept the planned studies?", "Prespecified endpoints, acceptance criteria"),
        ("\u2460 Scientific validity", "Is what we measure linked to the disease? (Lp(a) \u2192 heart disease)", "Literature + genetic evidence (Session 2); often no new study"),
        ("\u2461 Analytical performance", "Does the machine measure it correctly, every time?", "Precision, method comparison, detection limit, linearity, interference"),
        ("\u2462 Clinical performance", "Do results correctly sort the intended patients?", "Sensitivity/specificity or agreement vs a reference standard"),
        ("Submission", "Which route: 510(k), De Novo, or PMA?", "Study reports, prespecified analyses"),
        ("After market", "Does performance hold in routine use?", "Complaint and adverse-event trends, change assessment"),
    ], "Question 1 · a better blood test", n(), total,
       "\u2460\u2013\u2462 are the EU IVDR's three evidence questions; all three must be answered, each with its own evidence. \u2460 Scientific validity is about the analyte, not this machine: the Lp(a)\u2013heart disease link is established (Session 2 MR evidence), so literature usually suffices. \u2461 Analytical performance is about this machine in the lab: true value, repeatable, across the range, no interference; tested on samples. \u2462 Clinical performance is about results in the intended patients: correct classification against a reference method or diagnosis. Analogy: \u2460 temperature matters for fever; \u2461 this thermometer reads correctly; \u2462 its readings identify the patients with fever. A strong \u2460 does not prove \u2461 or \u2462. A claim of better detection needs a prespecified head-to-head comparison with the current standard test. Ask where variation comes from: sample, instrument, site, or measurement process. A known biomarker association (scientific validity) is not evidence that a new assay measures accurately. A significant-risk device study needs an approved IDE (21 CFR 812); many IVD studies on leftover or noninvasively collected specimens are exempt when results are not used for diagnosis without confirmation, but ethics review still applies. RA owns the pathway decision.",
       "ide,ivdr,mdcg", widths=[2.6, 4.4, 4.83])
    table_slide(prs, "Devices have three stages, not four phases", ["Device stage", "Purpose", "Size", "Drug counterpart"], [
        ("1 · Exploratory (first-in-human, feasibility/pilot)", "Refine device, procedure, population, protocol", "Very small · often ≤10 patients", "Roughly Phases I–II"),
        ("2 · Pivotal", "Definitive safety + effectiveness for the intended use", "Larger · statistically justified", "Phase III"),
        ("3 · Post-market", "Rare adverse events, long-term effectiveness", "Varies · interventional or observational", "Phase IV"),
        ("Is a trial needed?", "US: Class III (PMA) yes; many Class I/II via 510(k) or exemption, no", "EU: Class III + IIb implantables generally yes", "Not a fixed sequence"),
    ], "Question 1 · a better blood test", n(), total,
       "Yes, three general stages; the drug column is only a rough analogy. FDA splits exploratory into early feasibility and traditional feasibility. A pivotal study need not follow a pilot. No dose-finding phase, usually smaller studies, but a Class III implant can need a large pivotal trial. A clinical investigation is a new study; a clinical evaluation assesses all clinical data and every device needs one. For the blood-test machine, clinical evidence is usually a performance study on patient specimens. US significant-risk studies need an approved IDE plus IRB approval; EU investigations follow MDR Articles 62–82.",
       "greenlight,fda_efs", widths=[3.3, 3.5, 2.8, 2.23])
    scenario_slide(prs, "Question 2 · I built an AI model on the measurement",
        "The CardioLab Connect team trains an AI model that combines the Lp(a) result with age, sex, LDL cholesterol, blood pressure, and smoking, and shows clinicians a 10-year cardiovascular risk.",
        ["Is software a medical device?",
         "Does it follow the machine's route to market?",
         "What happens when the team retrains the model next year?"],
        "Question 2 · ask before answering", n(), total,
        "Show only the question and take two or three minutes of ideas, linking back to any AI presentation that proposed a patient-level prediction. The machine measured Lp(a); this software makes a new claim, an individual risk prediction, so the evidence question changes. Software is not automatically unregulated, and it does not inherit the machine's clearance: its own intended purpose decides.")
    table_slide(prs, "Is the software a device, and how risky is it?", ["State of condition", "Treat or diagnose", "Drive clinical management", "Inform clinical management"], [
        ("Critical", "IV", "III", "II"),
        ("Serious", "III", "II", "I"),
        ("Non-serious", "II", "I", "I"),
        ("Who decides", "EU: MDCG 2019-11 · IVDR or MDR", "US: device software function unless CDS criteria met", "IMDRF categories are not legal classes"),
    ], "Question 2 · Software as a Medical Device", n(), total,
       "SaMD is software intended for a medical purpose that is a device on its own. IMDRF N12 risk categories run from I (lowest) to IV. Let students place the risk model: it informs or drives management of a serious condition; ask what claim would move it. EU: MDCG 2019-11 Rev.1 (2025) says software using only IVD data is IVD software; with non-IVD inputs too, the IVDR applies when the purpose is substantially driven by IVD data, otherwise the MDR, where Rule 11 puts decision-informing software in class IIa or higher. This model mixes a lab result with blood pressure and history, so that is a real question for RA. Rev.1 calls AI medical software MDAI. US: FDA's clinical decision support guidance excludes some clinician-facing software; for a new AI model with no suitable predicate, De Novo is the usual route to consider.",
       "imdrf_samd,mdcg_sw", widths=[2.5, 3.1, 3.1, 3.13])
    table_slide(prs, "AI model: evidence and change control", ["Evidence (IMDRF)", "Question", "Typical statistical work"], [
        ("Valid clinical association", "Are the inputs associated with the predicted outcome?", "Literature, cohort, and genetic evidence (Session 2)"),
        ("Analytical (technical) validation", "Does the software compute correctly from its inputs?", "Verification vs a reference implementation; input errors, missing inputs"),
        ("Clinical validation", "Does the output predict well in the intended population?", "External validation: discrimination, calibration, subgroups, prespecified"),
        ("After launch", "Does performance hold, and how may the model change?", "Drift monitoring · locked vs adaptive · planned change control"),
    ], "Question 2 · Software as a Medical Device", n(), total,
       "The three IMDRF rows mirror the IVDR's scientific validity, analytical performance, and clinical performance. Familiar statistics: separate training, tuning, and test data; validate externally on other sites and periods; report calibration as well as the C-statistic; check performance by sex, age, and ancestry. High accuracy on the developer's own test set is not clinical validation. A locked model does not change after release; retraining changes a regulated device. FDA's final PCCP guidance (Dec 2024) lets the submission describe planned modifications and their validation so listed changes need no new submission. In the EU, a significant change goes back through change assessment and, where required, the notified body.",
       "imdrf_n41,fda_pccp", widths=[2.9, 4.2, 4.73])
    cards_slide(prs, "GDPR: useful data are not automatically usable data", [
        ("Define the purpose", "A useful dataset is not permission for every new use, including training an AI model.", "Governance"),
        ("Check the data", "Coded or pseudonymized information can remain personal data.", "Privacy"),
        ("Minimize access", "Request only what the approved analysis needs.", "Statistician's role"),
        ("Ask the owner", "The controller/privacy team establishes the lawful basis.", "Collaborator"),
    ], "Regulations · privacy", n(), total, "Keep legal articles off the slide. Participant consent is not blanket permission for every future use; a portal checkbox is not consent for research or model training. Pseudonymization is not anonymization. The statistician minimizes variables and avoids exposing identities in outputs.", "gdpr")
    cards_slide(prs, "ISMS: confidentiality, integrity, availability", [
        ("Confidentiality", "Appropriate people can access the data.", "C"),
        ("Integrity", "Results, transformations, and model versions stay trustworthy.", "I"),
        ("Availability", "Authorized work can continue when needed.", "A"),
        ("Not clinical evidence", "ISO/IEC 27001 is an ISMS reference; a certificate does not show the test or model works.", "Limit"),
    ], "Regulations · security", n(), total, "Familiar examples: controlled exports, versioned datasets and model versions, backup and recovery, records of changes. An ISMS has a defined organizational scope; check it before assuming it covers the portal or the analysis environment. Do not teach certification, control catalogs, or audits.", "iso")
    cards_slide(prs, "EU AI Act: an AI medical device is high-risk", [
        ("When", "AI that is a device needing a notified body under the MDR or IVDR.", "High-risk"),
        ("Two sets of rules", "Device evidence plus AI Act duties, in one technical file.", "Combined"),
        ("Duties", "Risk management · data governance · documentation and logging · information for users · human oversight · accuracy and robustness", "What changes"),
        ("Timing", "For devices, these duties apply from 2 August 2028.", "Date"),
    ], "Regulations · AI", n(), total,
       "The AI Act (Regulation (EU) 2024/1689) sits on top of the MDR and IVDR rather than replacing them. Article 6(1): high-risk when the AI is, or is a safety component of, a product under the listed EU legislation and that product needs third-party conformity assessment. MDCG 2025-6 / AIB 2025-1 (June 2025): devices above MDR class I or IVDR non-sterile class A map to high-risk; self-declared devices are not high-risk on this route but other duties such as transparency can apply; a performance study can also count as AI Act real-world testing. Data governance is statistical work: representative training data, missing data, subgroup performance. The original 2 August 2027 date was moved to 2 August 2028 by the Digital Omnibus, Regulation (EU) 2026/1744; check the consolidated text before quoting it outside class.",
       "aiact,omnibus,mdcg_ai")
    flow_slide(prs, "EU Data Act: trace an authorized result", [
        ("Assay", "What was measured?"),
        ("Record", "Units + timestamp"),
        ("Portal", "Who can see it?"),
        ("Export", "What data + metadata?"),
        ("Analysis", "What claim can it support?"),
    ], "Regulations · data access", n(), total,
       "Some connected-product data have user-access and sharing rules. Data Act questions depend on identifying a qualifying connected product, related service, user, data holder, and covered data; an online portal does not automatically settle applicability, and derived scores are not automatically covered product data. Data-access rights do not erase GDPR. The Act generally applies from 12 September 2025; a later date applies to the design obligation.", "dataact,gdpr")
    table_slide(prs, "Four frameworks · everyday examples", ["Framework", "What it is", "Usually in scope", "Usually not"], [
        ("GDPR", "EU law (2018) · personal data", "Lp(a) results linked to a patient ID · coded trial data from EU sites · genetic data · wearable data of EU residents", "Truly anonymized summary tables, such as a baseline TFL"),
        ("ISMS · ISO/IEC 27001", "International standard · voluntary certification · not an EU or Japanese law", "Hospital LIS and analysis server · versioned datasets and model weights · backups · vendor remote-maintenance access", "Proof that a test or model works clinically"),
        ("EU AI Act", "EU law (2024) · AI systems by risk level", "High-risk: AI that flags abnormal blood cells on an IVDR class B+ analyzer, or detects arrhythmia on an ECG · Transparency: a patient chatbot must say it is AI", "A fixed formula with no learning, such as calculated LDL"),
        ("EU Data Act", "EU law (2023) · data from connected products", "A hospital requests its connected analyzer's usage and error data from the maker · A patient shares glucose-sensor data with another app", "Results typed in by staff · derived risk scores"),
    ], "Regulations · examples", n(), total,
       "GDPR, the AI Act, and the Data Act are EU regulations. An ISMS is a management system, not a law; ISO/IEC 27001 is the international standard, and Japan runs a large certification scheme (ISMS-AC), which is why it is often associated with Japan. Japan's privacy law is the APPI, a separate law. One dataset can sit under several frameworks at once: connected-analyzer data that identify a patient fall under the Data Act and GDPR together, and the Data Act does not override GDPR. AI Act extremes for contrast: prohibited practices include emotion recognition in the workplace (since February 2025); general-purpose AI model duties apply from August 2025. These are teaching examples, not legal determinations; scope depends on the facts.",
       "gdpr,iso,aiact,dataact", widths=[2.0, 2.6, 4.63, 2.6])
    cards_slide(prs, "One product · five questions", [
        ("IVDR or MDR", "Does evidence support the intended purpose?", "RA + study team"),
        ("GDPR", "Is personal health data used appropriately for this purpose?", "Controller / privacy"),
        ("ISMS", "How are security risks managed within scope?", "Security owners"),
        ("AI Act", "Does the AI model meet its high-risk duties?", "RA + legal"),
        ("EU Data Act", "Do applicable product-data-access rights arise?", "Legal / product"),
        ("Statistician", "Design, evidence, and interpretable data — not legal determinations.", "Your role"),
    ], "Regulations · map", n(), total, "This is a map of questions, not proof that every framework applies identically. The statistician contributes evidence and interpretable data. EMA has specific device-related roles but is not the general EU device regulator.", "ivdr,gdpr,iso,aiact,dataact,ema_device", cols=3)
    cards_slide(prs, "Closing checks", [
        ("Coded data", "Does coded test-result data necessarily mean anonymous?", "No"),
        ("Security", "Does ISO/IEC 27001 establish clinical performance?", "No"),
        ("AI model", "Good accuracy on the developer's test set: retrain after launch freely?", "No"),
    ], "Session 3 · close", n(), total, "Let students explain one reason for each answer, then run the post-class survey. Retraining changes a regulated device: in the US only changes in an authorized PCCP avoid a new submission; in the EU significant changes go back through change assessment. A developer's test set is not clinical validation.", cols=3)
    cards_slide(prs, "Optional follow-up · no fourth class", [
        ("Diagnostic claim", "How does measurement differ from individual risk prediction?", "Read"),
        ("Data reuse", "Why is a useful dataset not automatically available for a new purpose?", "Reflect"),
        ("Careers", "Which core role would you like to explore next?", "Explore"),
    ], "Course close", n(), total, "Offer these as optional reading/reflection, not a new graded assignment.", cols=3)
    cards_slide(prs, "Backup · a proposed new use", [
        ("Question", "A data scientist proposes using hospital Lp(a) results to estimate trial feasibility.", "RWD"),
        ("Statistics", "The biostatistician asks how eligibility and missing measurements are defined.", "Design"),
        ("Governance", "The data controller/privacy and security teams check access and purpose.", "Appropriate use"),
        ("Evidence", "The assay team clarifies what its measurement claim supports.", "Interpret carefully"),
    ], "Backup · not presented", n(), total, "Use only if time allows. Ask what facts are missing before proposing an analysis. Do not treat this fictional scenario as a legal determination or device classification.", cols=2)
    cards_slide(prs, "Backup · remote and wearable data", [
        ("Collection changes", "Remote participation adds logistics and source questions.", "Operations"),
        ("Streams are messy", "Timing, missingness, device versions, and adherence matter.", "Data quality"),
        ("Endpoints need evidence", "A stream is not automatically a validated endpoint.", "Interpretation"),
    ], "Backup · not presented", n(), total, "Use only if time allows. Drug phases, laboratory diagnostics, wearables, and software do not share one automatic pathway.", cols=3)
    assert next(counter, None) is None, "Session 3 slide count does not match total"
    prs.save(OUT / "session-3-diagnostics-eu-data.pptx")

if __name__ == "__main__":
    figure = synthetic_figure()
    session1()
    session2(figure)
    session3()
    figure.unlink(missing_ok=True)
    for item in sorted(OUT.glob("*.pptx")):
        print(f"Generated {item.relative_to(ROOT)} ({item.stat().st_size:,} bytes)")
