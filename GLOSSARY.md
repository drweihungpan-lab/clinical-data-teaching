# Glossary

Terms as this course uses them. Use these words in lessons, slides, and issues; where a term lists names to avoid, don't drift to them.

## Development stages and milestones

Stage names follow Angelini Pharma's preclinical-research overview (see [references](docs/teaching/references.md)).

- **Target identification and validation**: finding a gene, protein, or pathway that drives a disease and gathering evidence that changing it would help. Ends at a **validated target**.
- **Hit identification to lead optimization**: finding molecules that act on the target (hits), then improving them (leads) for potency, selectivity, and drug-like properties. Ends at a **preclinical candidate**.
- **Preclinical development**: formal safety/toxicity (GLP), DMPK, and CMC work on one chosen molecule. Ends at a **clinical candidate** and the **IND/CTA** application.
- **IND/CTA gate**: permission to start human trials (US Investigational New Drug application; EU Clinical Trial Application). The boundary between the early-stage roles and the clinical roles.
- **Phase 0**: an optional exploratory human study with very small, non-therapeutic doses, run under a reduced preclinical package. Most programs, including SLN360, start at Phase I. Not part of the course's Phase I–IV table.
- **Design–make–test–learn (DMTL) loop**: the iterative cycle in lead optimization: models propose molecules, chemists make them, assays test them, and results update the models.

## Bioinformatics primer (Session 2)

- **SNP (single-nucleotide polymorphism)**: a one-letter difference in DNA between people. Used as the unit of genetic variation in GWAS, eQTL, and MR.
- **NGS (next-generation sequencing)**: technology that reads millions of short DNA or RNA fragments ("reads") in parallel. Produces the raw data for genotyping and RNA-seq.
- **GWAS (genome-wide association study)**: tests many SNPs one at a time for association with a trait. Results are shared as **summary statistics** (effect size and standard error per SNP). A GWAS hit is an association, not a cause.
- **RNA-seq**: NGS applied to RNA; measures how strongly each gene is switched on, as a count table (genes × samples).
- **eQTL (expression quantitative trait locus)**: a SNP associated with how strongly a gene is expressed, usually in a particular tissue. Links a GWAS hit to a likely gene.
- **Lp(a) (lipoprotein(a))**: an LDL-like particle carrying apolipoprotein(a), the protein made from the *LPA* gene in liver cells. Levels are more than 90% genetically determined, largely by the number of **KIV-2** repeats in *LPA*.
- **Promoter / enhancer**: DNA "switch" regions that control how strongly a gene is expressed; most disease-associated GWAS variants are non-coding and many sit in such regions.
- **Mendelian randomization (MR)**: instrumental-variable analysis using genetic variants as instruments to test whether an exposure causes an outcome. **Drug-target MR** uses variants in the gene a drug would target (e.g. *LPA*).

## Clinical data standards (Session 2)

- **CDISC (Clinical Data Interchange Standards Consortium)**: the global nonprofit that writes the shared standards for clinical-research data. SDTM and ADaM are required for drug-study data submitted to FDA and PMDA.
- **CDASH**: the CDISC standard for collecting data on the case report form, designed to map cleanly into SDTM.
- **SDTM (Study Data Tabulation Model)**: the CDISC standard for organizing collected data into topic **domains** (DM, AE, VS, LB, …). Answers "what was collected?"
- **SEND**: the nonclinical (animal-study) counterpart of SDTM.
- **ADaM (Analysis Data Model)**: the CDISC standard for analysis datasets built from SDTM (e.g. **ADSL**, one row per participant), with derived values such as baseline and change from baseline. Answers "what does the analysis need?" In lessons, *analysis-ready data* means ADaM-style data.
- **Traceability**: being able to follow each analysis value back to SDTM and each SDTM value back to its source.
- **SDTM-style / ADaM-style**: how this course labels its simplified teaching CSVs. Never call them standards-conformant.

## Roles

See [roles.md](docs/teaching/roles.md) for responsibilities and outputs.

- **Biostatistician**: clinical-trial design and planned inference. Use for clinical work only; for laboratory and animal work, use *nonclinical statistician*.
- **Nonclinical statistician**: design and analysis of laboratory, animal, toxicology, and CMC studies. Avoid calling this role a "biostatistician" in course materials.
- **Data scientist**: exploration, modelling, and integration of additional data, in both discovery (molecules, screens) and clinical development (RWD, feasibility). In discovery the same role is often titled *computational chemist* or *cheminformatician*; the course uses **data scientist** and mentions those titles.
- **Bioinformatician**: processing and interpretation of genetic and omics data, mainly for target identification and validation.
- **Statistical programmer**: reproducible implementation of agreed clinical data and analysis specifications.
- **Data manager**: complete, consistent, usable clinical observations.

## Examples

- **SLN360**: the real, published Phase 1 study of an siRNA lowering Lp(a). The course's real drug-development anchor. Its target, **Lp(a)** (gene *LPA*), is the running example for target validation.
- **EDU-LPA-001**: the invented two-arm teaching dataset. Never call its arms SLN360 doses.
- **CardioLab Connect**: the fictional diagnostic product for Session 3. In Session 3's second question it gains a fictional **AI risk model** built on its Lp(a) result.

## Devices and AI software (Session 3)

- **IVD (in vitro diagnostic)**: a device that examines specimens taken from the body, such as blood. Regulated in the EU by the **IVDR** (classes A–D); most other devices fall under the **MDR** (classes I–III).
- **Intended use / intended purpose**: what the manufacturer claims the product is for (what it measures or outputs, in whom, for what decision). It sets the device class and the evidence needed. *Intended use* is the US term; *intended purpose* is the EU term.
- **Device study stages**: exploratory (feasibility or pilot), pivotal, and post-market. Don't call them phases; drug Phases I–IV do not apply to devices.
- **SaMD (Software as a Medical Device)**: software intended for a medical purpose that is a device on its own, not part of hardware. **IMDRF risk categories** I–IV describe its risk; they are not legal classes.
- **PCCP (Predetermined Change Control Plan)**: an FDA mechanism that lets a manufacturer describe planned changes to an AI-enabled device, such as retraining, and how they will be validated, in its marketing submission.
- **EU AI Act**: the EU regulation on AI systems (Regulation (EU) 2024/1689). An AI medical device that needs a notified body under the MDR or IVDR is **high-risk** under it.
- **Notified body**: an organization designated by an EU member state to assess device conformity. Not a government regulator like FDA.
