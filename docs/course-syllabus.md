# Course Syllabus: Data Processing in Clinical Trials & the Bio-Pharma Ecosystem

## Course Overview

**Total duration:** 6 hours  
**Format:** 3 sessions, 2 hours per session  
**Target audience:** Master's students with a statistics background and no assumed clinical-trial experience

**Teaching style:** Knowledge transfer, high-level examples, brief interpretation checks; no required coding

**Teaching package:** [Instructor guide](teaching/instructor-guide.md), [three lessons](../README.md), synthetic CSVs, TFL examples, surveys, and presentation guidance

## Course Objective

This intensive course bridges the gap between academic statistics and the global biopharmaceutical industry. Students will develop a practical understanding of:

- The drug and medical device development lifecycle
- The corporate ecosystem surrounding clinical development, including Pharma, Biotech, CROs, and CMOs
- Regulatory landscapes and data standards used in clinical research
- The evolving roles of Biostatisticians and Data Scientists in the era of artificial intelligence and digital health

## Learning Outcomes

By the end of the course, students should be able to:

1. Describe the objectives, data, and statistical characteristics of clinical trial Phases I–IV.
2. Explain how Pharma, Biotech, CRO, and CMO organizations contribute to the biopharma value chain.
3. Compare the responsibilities, outputs, and handoffs of Biostatisticians, Data Scientists, Statistical Programmers, and Data Managers, with brief awareness of Data Governance, QA, RA, and clinical teams.
4. Describe the data processing work in each preclinical stage, from target identification and lead optimization to preclinical development and the IND/CTA gate, and which roles (bioinformatician, data scientist, nonclinical statistician) perform it.
5. Give examples of real-world data, such as Taiwan's NHI claims database, and explain how they relate to clinical trials, including feasibility.
6. Explain what CDISC is and the purpose of SDTM, ADaM (analysis-ready data), and TFLs without building them.
7. Explain how a new diagnostic device and AI software built on its measurement reach the market (classification, device study stages, Software as a Medical Device), and recognize the evidence, privacy, information-security, AI, and data-access questions they raise, with high-level IVDR, GDPR, ISMS, EU AI Act, and EU Data Act context.

## Shared Examples and Participation

- The published **SLN360 phase 1 study** is the real drug-development example. Its Lp(a) biomarker findings are discussed at a high level; no confidential information or actual patient-level records are used.
- A separate invented **EDU-LPA-001** dataset demonstrates the shape and purpose of SDTM-style domains, analysis-ready data, and TFLs. Its design and results are not those of SLN360.
- A separate fictional **CardioLab Connect** Lp(a) blood-test product and portal anchor session 3. It is not a Silence Therapeutics product or a SLN360 companion diagnostic.
- Each session includes a ten-minute break. After session 1, every student completes a take-home exercise: find terminated trials on ClinicalTrials.gov and sort the reasons they stopped into science versus operations. The instructor picks two students to present it (at most five slides) at the start of session 2.
- After session 2, every student completes a second take-home exercise: read [Zhang et al., *Nature Medicine*, 2025](https://doi.org/10.1038/s41591-024-03434-4) on AI in drug development, choose one part of the pipeline AI could improve, and prepare five slides. Students present them over coffee at the instructor's office hour (Wednesday 2 December 2026, 10:00–12:00) or at another booked appointment.
- Session 3 starts with five student AI presentations of up to 10 minutes each, picked at random from the AI take-home exercise. The topics after session 3 are optional follow-up reflection with no extra meeting. Surveys bracket the complete course; presentations and knowledge checks are ungraded.

## Session Schedule

### Session 1: Drug Development Lifecycle & the Corporate Ecosystem

**Duration:** 2 hours

#### Opening Scenario: A Perfect Discovery

- Start from an invented researcher's published mouse study and ask what is missing before a clinical trial.
- Sort the gaps into two directions: science (reproducibility, biology, safety, human evidence) and business/operations (funding, market, manufacturing, permission to start).

#### The Clinical Trial Pipeline

- Introduce protocol, endpoints, randomization, blinding, and safety monitoring before discussing phases.
- Deconstruct Phases I–IV by examining their objectives, typical sample sizes, endpoints, and data collection requirements.
- Trace the progression from early safety and dose-finding studies through confirmatory trials and post-market surveillance.
- Discuss how the purpose and structure of clinical data change across the development lifecycle.
- Use the published SLN360 study to explain evidence that supports continuing, changing, or stopping development, without detailed dose-cohort analyses.

#### Mapping the Global Industry Ecosystem

Taught as the invented researcher's journey from paper to first patient: university grant and patent, spin-out biotech and venture funding, a light market check, preclinical safety studies and a clinical batch, permission to start (FDA IND; EU clinical-trial application), and a pharma partner for later phases.

- **Pharma:** Understand the operating model, product portfolio, development strategy, and data assets of large pharmaceutical companies.
- **Biotech:** Explore science-driven development, funding models, partnerships, and the role of focused data assets.
- **Biopharmaceuticals:** Situate biologics and advanced therapies within the broader industry landscape.
- **CROs (Contract Research Organizations):** Examine their role in clinical trial execution, statistical programming, data management, and operational delivery.
- **CMOs (Contract Manufacturing Organizations):** Introduce the connection between clinical development data and chemistry, manufacturing, and controls (CMC).

### Session 2: Professional Roles, Biology, and Clinical Data

**Duration:** 2 hours

#### Before the Trial: Biology and Data Work from Target Identification to First-in-Human

Taught before the break, after a one-slide overview of roles along the pipeline, following the stages in Angelini Pharma's preclinical-research overview and the real Lp(a) target behind SLN360.

- **Early-stage roles:** Bioinformatician, Data Scientist (in discovery often titled computational chemist), and Nonclinical Statistician, and how they hand off to the clinical roles.
- **Biology and bioinformatics primer, for students with no biology background:** DNA → RNA → protein and SNPs; Lp(a) as a particle; NGS, gene regulation, eQTL, and Mendelian randomization. Each is presented as a question, a data type, and one familiar statistical method used in practice, without formulas.
- **Target identification and validation:** genetic, omics, screening, and literature data and their processing; Lp(a) as a case of genetic evidence and Mendelian randomization turning an association into a validated target.
- **Hit identification to lead optimization:** what a drug target is biologically and how it shapes the type of medicine; what hits, leads, and candidates are and why leads must be optimized; virtual screening, QSAR, structure prediction, and ADMET prediction; and testing predictions in the lab through the design–make–test–learn loop.
- **Preclinical development:** GLP toxicity, safety pharmacology, DMPK, and CMC from the nonclinical statistician's perspective, ending at the IND/CTA gate and first-in-human (optional Phase 0, usually Phase I).

#### Clinical Roles and Handoffs (after the break)

| Role | Typical focus | Representative methods and outputs | Common tools and data contexts |
| --- | --- | --- | --- |
| **Biostatistician** | Trial design and planned inference | Design rationale, analysis plans, interpretation | Collaborates with clinicians, Data Managers, and Statistical Programmers |
| **Data Scientist** | Exploration and RWD informing design | Exploratory findings, predictive approaches, recruitment-feasibility estimates | Collaborates with clinical, statistical, governance, and engineering teams |
| **Statistical Programmer** | Reproducible implementation and output checks | Standardized/analysis datasets and TFLs | Implements agreed specifications with statistical and data-management teams |
| **Data Manager** | Usable collected observations | Collection specifications, queries, reconciled database | Works with sites, CRAs, laboratories, statisticians, and programmers |

Discuss overlap rather than defining professions by software. Compare SAS (proprietary) and R (open source) as the statistical programmer's tools: cost, support, validation, and the fact that FDA does not require any specific software. Introduce Data Governance, QA, RA, investigators, CRAs, and Clinical Operations briefly through handoffs. Use one instructor-led missing-lab-result scenario.

#### Conceptual Clinical-Data Workflow

- CDISC in brief: CDASH for collection, SDTM for organized domains, ADaM for analysis datasets, and why FDA and PMDA require standardized study data.
- Clinical question → design → collected observations → SDTM-style domains → analysis-ready data → TFLs → development decision.
- Show a few DM, AE, VS, and LB records, a small analysis-ready illustration, and representative TFLs.
- Explain purpose and ownership, not mapping rules, variable derivations, or code.

### Session 3: Frontier Sectors & Regulatory Frameworks

**Duration:** 2 hours

#### Diagnostic Products and Digital Health

- Contrast changing biology with measuring it; connect intended use to evidence questions using the separate fictional Lp(a) test and portal.
- Introduce scientific validity, analytical performance, and clinical performance under the IVDR at a high level.
- Pose two questions to the class before teaching them: how an invented Lp(a) machine reaches the market (device classes in the US and EU, analytical then clinical evidence, three device study stages), and how an AI risk model built on the measurement does (Software as a Medical Device, IMDRF risk categories, clinical evaluation, change control). Do not transfer drug phases or another jurisdiction's device classes directly to the IVD case.

#### Regulatory Frameworks and Compliance

- Use a simple connecting diagram: **IVDR or MDR** (evidence for intended purpose), **GDPR** (appropriate processing of personal data), **ISMS / ISO/IEC 27001** (information-security management), **EU AI Act** (duties for high-risk AI, including AI medical devices), and **EU Data Act** (applicable connected-product data access).
- Keep these frameworks and the QA/RA distinction as supporting context for statistics students; no detailed legal articles, audit procedures, or certification training.
- Retain concise FDA/EMA medicine-development, CDISC, and GCP context where it supports the workflow. EMA is not the general EU device regulator.
- Discuss data integrity, provenance, controlled access, and appropriate collaboration; do not assume every framework applies identically to every portal or assay.

## Prerequisites

Students should have:

- A basic understanding of statistical inference.
- Familiarity with regression models.
- An interest in healthcare, clinical research, or the pharmaceutical and medical device industries.

Prior experience with SAS, R, Python, clinical trials, or regulatory submissions is helpful but not required.

## Key Terms

**Biopharma**, **Biotech**, **CRO**, **CMO/CDMO**, **protocol**, **endpoint**, **TFL**, **CDISC**, **SDTM**, **ADaM**, **GCP**, **RWD/RWE**, **QA**, **RA**, **IVDR**, **GDPR**, **ISMS**, **ISO/IEC 27001**, **EU Data Act**, **FDA**, and **EMA**.

For the current source register and detailed references, see [teaching references](teaching/references.md).
