# Session 2 — Professional roles, biology, and clinical data

**Duration:** 120 minutes, including presentations and a ten-minute break. **Outcome:** explain the data roles along the development pipeline, the biology and data behind each stage from target identification to first-in-human, and how clinical data and evidence move through development.

| Minutes | Content |
| --- | --- |
| 0–10 | Take-home presentations: why did these trials stop? |
| 10–20 | Roles along the pipeline and the early-stage roles |
| 20–75 | Before the trial: biology, bioinformatics, and the path to first-in-human |
| 75–85 | Break |
| 85–100 | Clinical roles and handoffs |
| 100–110 | Conceptual SDTM/analysis/TFL demonstration |
| 110–117 | RWD feasibility |
| 117–120 | Recap, checks, and next topic choices |

**Opening presentations (0–10).** Pick one or two students to present the [session-1 take-home exercise](presentations.md#after-session-1-take-home-exercise--why-did-these-trials-stop) very briefly, at most five slides. Use any remaining minute for one question: did operations reasons outnumber science reasons, and what denominator did each person use? Bridge to today: the "Why Stopped" field is a real example of messy, partly missing data, which is what the data roles in this session handle. Today we also go back one step: before any trial can stop, someone had to choose the target and the molecule, and that work is data work too.

## Slide 1 — Roles along the pipeline

**Slide text**

| Discovery → preclinical | Clinical trials |
| --- | --- |
| Bioinformatician: turns genetic and omics data into target evidence | Biostatistician: shapes the question and planned inference |
| Data scientist: models molecules, screens, and integrated data | Data scientist: explores additional data and hypotheses |
| Nonclinical statistician: designs and analyzes lab and animal studies | Data manager: makes collected observations usable |
| | Statistical programmer: makes the analysis reproducible |

- Same evidence chain, different data: genes, cells, molecules, and animals first, then patients.

**Instructor notes**

Use the [role reference](roles.md) as a handout. State that these are typical responsibilities, not impermeable boundaries. Software preferences differ by team; neither SAS nor Python defines a profession. Students should recognize the task and output before they recognize the tool. The data scientist appears in both columns on purpose: the same skills apply to molecules in discovery and to patient records in clinical development. The next slide covers the left column. The four clinical roles return after the break, once the story reaches the trial.

## Slide 2 — Early-stage roles

**Slide text**

| Role | Main question | Typical outputs |
| --- | --- | --- |
| Bioinformatician | Which genes or pathways drive the disease? | Processed omics data, target evidence, enrichment and network analyses |
| Data scientist (in discovery, often titled computational chemist) | Which molecules should we make and test next? | Screening rankings, property and ADMET predictions |
| Nonclinical statistician | Is this lab or animal result real, and what dose is safe to start with? | Study designs, dose-response and toxicity analyses, assay validation, first-dose rationale input |

**Instructor notes**

Titles vary more in discovery than in clinical development: the same work may sit under bioinformatics, computational biology, or cheminformatics. Teach the task, not the title. The nonclinical statistician is distinct from the clinical biostatistician: the units are animals, wells, plates, and batches rather than patients, and the main regulatory frameworks are GLP and ICH safety and quality guidelines rather than GCP. Many statistics graduates start in exactly these roles, so it is worth naming them. Most early-stage roles hand off before the first patient is dosed; the clinical roles take over from there.

## Slide 3 — Before the trial: the stage map

**Slide text**

| Stage | Main activities | Milestone at the end | Data roles most involved |
| --- | --- | --- | --- |
| Target identification and validation | Disease associations, in vitro/in vivo evidence, literature and competitor analysis | Validated target | Bioinformatician, statistician |
| Hit identification to lead optimization | In silico/in vitro screening, compound design and synthesis, efficacy, DMPK and safety assays | Preclinical candidate | Data scientist, bioinformatician |
| Preclinical development | Non-GLP/GLP safety and toxicity studies, advanced DMPK, CMC | Clinical candidate → IND/CTA | Nonclinical statistician |

- Ask the room: which row would you want to work in, and why?

**Instructor notes**

The stages are adapted from Angelini Pharma's [What is preclinical research?](https://www.angelinipharma.com/media/snoplmrm/what-is-preclinical-research.pdf) infographic. Our slide is redrawn, not a copy of their graphic. Each milestone is a decision gate: the program stops unless the evidence supports the next, more expensive stage. Take a quick show of hands on the question and note that each row needs a different kind of statistics. This connects to Session 1's opening: Dr. Lin's mouse result sits somewhere inside the first row, and everything in this table still has to happen before the first patient. Then follow one real target, Lp(a), through the rows.

## Slide 4 — Biology in one slide

**Slide text**

- DNA is the instruction book; a **gene** is one instruction.
- DNA → RNA → protein: a gene is copied into RNA, and RNA is used to build a protein.
- A **SNP** (single-nucleotide polymorphism) is a one-letter difference in DNA between people.
- Every cell has the same DNA, but each tissue switches on different genes.

**Instructor notes**

This slide exists so that the next five make sense to students with no biology background. Use the "instruction book" analogy: DNA is the book, a gene is one recipe, RNA is a photocopy of the recipe taken to the kitchen, and the protein is the dish. A SNP is a one-letter spelling difference in the book. Most SNPs do nothing; some change the recipe or how often it gets photocopied. The last bullet sets up RNA-seq and eQTL: the liver and the brain carry the same book but read different pages. For Lp(a): the *LPA* gene is read mainly in the liver, and people's *LPA* spelling largely determines their Lp(a) level. Plain-language references: [NHGRI central dogma](https://www.genome.gov/genetics-glossary/Central-Dogma), [NHGRI SNPs](https://www.genome.gov/genetics-glossary/Single-Nucleotide-Polymorphisms-SNPs).

## Slide 5 — Lp(a): the particle

**Slide text**

- Lp(a) is an LDL-like cholesterol particle with an extra protein, **apolipoprotein(a)**, attached.
- Apo(a) is made only in liver cells.
- High Lp(a) is a cause of atherosclerotic heart disease and aortic valve stenosis.
- About 1.4 billion people have elevated levels.
- Lp(a) is more than 90% genetically determined; lifestyle changes it very little.

**Instructor notes**

Build on "Biology in one slide": apo(a) is the protein made from the *LPA* gene, and it is made exclusively in liver cells (hepatocytes). Lp(a) carries oxidized phospholipids and has pro-inflammatory and pro-atherosclerotic properties. Lifestyle interventions have minimal impact; one diet pattern shifts levels by only about 10–15%. Its resemblance to plasminogen once suggested a role in blood clots, but the 2022 consensus found human data do not support a meaningful link to venous thrombosis, so do not teach that. The statistical hook: a biomarker mostly fixed at birth is ideal for genetic study, because genes act like a natural randomization. All facts on this slide come from the [European Atherosclerosis Society consensus statement (Kronenberg et al., Eur Heart J, 2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9639807/).

## Slide 6 — The LPA gene: why levels differ so much

**Slide text**

- The *LPA* gene contains a repeated segment, **kringle IV type 2 (KIV-2)**; the number of copies differs between people.
- Fewer repeats → a smaller apo(a) protein → more Lp(a) in the blood.
- Larger apo(a) proteins are more often broken down inside the liver cell before release.
- Repeat number explains roughly 30–70% of the variation, depending on ancestry; other variants explain more.

**Instructor notes**

This is the biology behind the statistics: a "size" difference in the gene plus single-letter SNPs determine most of a person's level. Even among people with the same apo(a) size, levels can differ up to 200-fold between unrelated individuals, so other regulatory variants must also matter. Two data points for the room: here the *number of copies* of a DNA segment matters, not just single letters; and the gene behaves differently across ancestries, which affects how well results from one population transfer to another. Source: [Kronenberg et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9639807/).

## Slide 7 — NGS: reading DNA and RNA

**Slide text**

| Question | How do we read someone's DNA, or which RNA a tissue is making? |
| --- | --- |
| Data type | Millions of short "reads" (fragments of text such as `ACGTTGCA…`) matched to a reference genome |
| Statistics in practice | Quality control first: is each letter trustworthy, and is a difference a real SNP or a sequencing error? |

*Invented example:* four reads cover one position where the reference says `A`; three reads say `G` and one says `A` → probably a real `A/G` SNP in this person, not a sequencing error.

**Instructor notes**

Next-generation sequencing (NGS) reads millions of short DNA or RNA fragments in parallel and has made sequencing cheap enough for large studies ([NHGRI DNA sequencing fact sheet](https://www.genome.gov/about-genomics/fact-sheets/DNA-Sequencing-Fact-Sheet)). The output is not a tidy table: it is text that must be aligned and checked before anything else. This is the bioinformatician's first job, and the message for statisticians is that every later analysis inherits the quality of this step. The same machines produce the data for genotyping (DNA) and RNA-seq (RNA). Large GWAS often use cheaper genotyping arrays instead of full sequencing; mention only if asked.

## Slide 8 — GWAS: which variants go with disease?

**Slide text**

| Question | Which SNPs are more common in people with the disease or a higher biomarker? |
| --- | --- |
| Data type | A table of people × SNPs (each cell 0, 1, or 2 copies of a letter) plus the trait |
| Statistics in practice | One regression per SNP, millions of times, with a very strict significance bar |

*Invented example:*

| Person | SNP 1 | SNP 2 | … | Lp(a), mg/dL |
| --- | --- | --- | --- | --- |
| P001 | 0 | 2 | … | 12 |
| P002 | 1 | 0 | … | 85 |
| P003 | 2 | 1 | … | 140 |

**Instructor notes**

A genome-wide association study (GWAS) tests hundreds of thousands to millions of SNPs, one at a time, for association with a trait ([NHGRI GWAS fact sheet](https://www.genome.gov/about-genomics/fact-sheets/Genome-Wide-Association-Studies-Fact-Sheet); [Uffelmann et al., Nature Reviews Methods Primers, 2021](https://www.nature.com/articles/s43586-021-00056-9)). Statistically it is ordinary regression; what is special is the scale. Optional question: "If we test 1 million SNPs at p < 0.05 and none truly matter, how many hits do we expect?" About 50,000, which is why GWAS uses a genome-wide threshold of about 5 × 10⁻⁸. Two real-world points: a GWAS hit is an association, not a cause, and the nearest gene is not always the gene responsible. Results are shared publicly as summary statistics (effect size and standard error per SNP), for example in the [GWAS Catalog](https://www.ebi.ac.uk/gwas/); that sharing is what makes the MR slide possible.

## Slide 9 — RNA-seq: which genes are switched on?

**Slide text**

| Question | Which genes are more or less active in diseased tissue than in healthy tissue? |
| --- | --- |
| Data type | A count table: genes × samples, each cell the number of RNA reads from that gene |
| Statistics in practice | Compare two groups for 20,000 genes at once while controlling false discoveries |

*Invented example:*

| Gene | Healthy 1 | Healthy 2 | Disease 1 | Disease 2 |
| --- | --- | --- | --- | --- |
| Gene A | 520 | 480 | 1,950 | 2,100 |
| Gene B | 30 | 35 | 28 | 33 |

**Instructor notes**

RNA-seq uses NGS on RNA instead of DNA, so it measures activity rather than inherited spelling. Data-type considerations matter more than the test itself: values are counts, samples are sequenced to different depths and must be normalized, and samples processed on different days can differ for technical reasons (batch effects). Because thousands of genes are tested, results are reported with false-discovery-rate control rather than raw p-values ([Conesa et al., Genome Biology, 2016](https://doi.org/10.1186/s13059-016-0881-8)). For target identification, a gene switched on in diseased tissue is a candidate, but again association, not proof. Public atlases such as [GTEx](https://gtexportal.org/home/) show where each gene is normally active.

## Slide 10 — Gene regulation: from SNP to expression

**Slide text**

- Genes have "switch" regions in DNA: **promoters** next to the gene and **enhancers** further away.
- Proteins called **transcription factors** bind these switches to turn a gene up or down.
- A SNP inside a switch can change how well the factor binds, so the gene makes more or less RNA.
- About 93% of disease-associated GWAS variants lie outside the protein-coding parts of genes.

**Instructor notes**

This slide explains why the next one (eQTL) is needed. Students often assume a disease variant breaks a protein; usually it does not. Most GWAS hits sit in non-coding DNA, often in regulatory regions ([Maurano et al., Science, 2012](https://doi.org/10.1126/science.1222794)), where they plausibly change *how much* of a gene is made, and in which tissue, rather than *what* is made. Analogy: the SNP does not change the song, it turns the volume knob, perhaps in only one room of the house. A promoter is the region where reading of a gene starts ([NHGRI](https://www.genome.gov/genetics-glossary/Promoter)). Consequence for data work: linking a non-coding GWAS hit to a gene needs expression data from the right tissue, which is what an eQTL study provides.

## Slide 11 — eQTL: linking a SNP to a gene's activity

**Slide text**

| Question | Does this SNP change how strongly a gene is switched on? |
| --- | --- |
| Data type | Genotype and RNA-seq from the same people and tissue |
| Statistics in practice | Regress gene expression on genotype (0, 1, 2) |

*Invented example:* people with `AA` have low expression of Gene X, `AG` medium, `GG` high → the SNP is an expression quantitative trait locus (eQTL) for Gene X.

**Instructor notes**

An eQTL joins the two previous slides: genotype (from GWAS-style data) and expression (from RNA-seq). Its practical value is that it answers the question a GWAS cannot: which gene is the hit acting through? If a disease-associated SNP is also an eQTL for a nearby gene in a relevant tissue, that gene becomes a much stronger target candidate. The GTEx Consortium mapped eQTLs across dozens of human tissues ([GTEx Consortium, Science, 2020](https://doi.org/10.1126/science.aaz1776)); effects can differ by tissue, which is why tissue choice is a data consideration. Similar ideas apply to proteins (pQTL). Keep it to the picture: three genotype groups, three expression levels.

## Slide 12 — Mendelian randomization: from association to cause

**Slide text**

```mermaid
flowchart LR
    G["Gene variant (SNP)"] --> X["Exposure, e.g. Lp(a) level"]
    X --> Y["Outcome, e.g. heart disease"]
    U["Lifestyle, other confounders"] --> X
    U --> Y
```

- Genes are allocated at conception, like a natural randomized trial.
- Three conditions in plain words: the variant changes the exposure; it affects the outcome only through the exposure; and it is not linked to the confounders.
- Uses published GWAS results for the exposure and the outcome, no new patients needed.

**Instructor notes**

Mendelian randomization (MR) is instrumental-variable analysis with genetic variants as instruments; students who know IV from econometrics will recognize it. The main reference is [Boehm and Zhou, Comput Struct Biotechnol J, 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9123217/), a review of MR methods; our diagram is redrawn, not copied from it. Keep the slide conceptual. If students ask for more: with one SNP, the causal estimate is the ratio of the SNP–outcome effect to the SNP–exposure effect (the Wald ratio); with many SNPs, these ratios are combined by inverse-variance weighting (IVW). The second and third conditions cannot be tested directly; the main threat is pleiotropy (the variant affects the outcome through another route), so analysts run sensitivity methods such as MR-Egger and the weighted median, which stay valid under different kinds of violation. Most MR today is "two-sample": exposure and outcome effects come from different published GWAS, which is why sharing summary statistics matters. When the variants sit inside the gene that a drug would target, as with *LPA*, this is called drug-target MR. The next two slides summarize the data types and then show the Lp(a) result.

## Slide 13 — Target identification: the data

**Slide text**

| Data | Typical processing | Question it helps answer |
| --- | --- | --- |
| Human genetics (GWAS, biobanks) | QC, association testing, fine-mapping, Mendelian randomization | Does variation in this gene change disease risk? |
| Expression atlases and RNA-seq | Normalization, differential expression, tissue specificity | Where and when is the gene expressed? |
| Proteomics and metabolomics | Batch correction, differential abundance, pathway and network analysis | Is the protein or pathway altered in disease? |
| CRISPR/RNAi screens | Hit calling, false-discovery control | What happens to cells when the gene is switched off? |
| Literature, patents, competitor pipelines | Text mining, curated databases | Is the target new, and who else is working on it? |

**Instructor notes**

Use this as the recap of the primer: each row is one of the data types just introduced, plus literature. This is the bioinformatician's main territory. Name public resources rather than tools: the [GWAS Catalog](https://www.ebi.ac.uk/gwas/) for published genetic associations, [GTEx](https://gtexportal.org/home/) for normal-tissue expression, and the [Open Targets Platform](https://platform.opentargets.org/), which integrates genetics, expression, literature, and drug evidence into target–disease scores. Statistics students already know the core problems: multiple testing across 20,000 genes, batch effects, confounding, and the difference between association and cause. Why the investment is worth it: drug mechanisms with human genetic support had about 2.6 times the probability of clinical success of those without it ([Minikel et al., Nature, 2024](https://www.nature.com/articles/s41586-024-07316-0)), building on an earlier estimate of roughly double ([Nelson et al., Nature Genetics, 2015](https://www.nature.com/articles/ng.3314)). This is a retrospective, observational estimate across programs, not a guarantee for any one target.

## Slide 14 — Validating a real target: Lp(a)

**Slide text**

- Observation: people with high Lp(a) have more heart attacks. Is this cause or correlation?
- Genetics: variants in the *LPA* gene raise Lp(a) levels and coronary risk.
- Mendelian randomization: genes are assigned at conception, like a natural randomized trial.
- Result: a 10 mg/dL lower genetically predicted Lp(a) was associated with 5.8% lower coronary heart disease risk.
- Design implication: large absolute reductions, about 100 mg/dL, may be needed for a meaningful benefit.

**Instructor notes**

This is the statistician's moment in discovery. Observational studies linked Lp(a) to cardiovascular disease, but confounding could not be excluded. Genetic studies showed that *LPA* variants associated with higher Lp(a) were also associated with coronary disease ([Clarke et al., NEJM, 2009](https://doi.org/10.1056/NEJMoa0902604); [Kamstrup et al., JAMA, 2009](https://doi.org/10.1001/jama.2009.801)). Because alleles are allocated at conception, they are less exposed to lifestyle confounding and reverse causation; that is the logic of Mendelian randomization, with its own assumptions (the variant must affect disease only through Lp(a)). [Burgess et al., JAMA Cardiology, 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6481553/) estimated the 5.8% figure and concluded that reductions of approximately 100 mg/dL might be needed to match the benefit of lowering LDL-C by 1 mmol/L. That last sentence is a trial-design input: it tells developers that modest lowering is unlikely to be enough, which is one reason potent approaches such as siRNA attracted interest. SLN360, the course's Phase 1 example, measured exactly this biomarker. Do not claim knowledge of Silence Therapeutics' internal target-selection process; the genetic evidence is public, the company's decision-making is not.

## Slide 15 — What is a drug target, biologically?

**Slide text**

| Target type | What a medicine does | Example of the idea |
| --- | --- | --- |
| Enzyme | Blocks a protein that carries out a chemical reaction | Statins block an enzyme that makes cholesterol |
| Receptor or ion channel | Blocks or activates a protein on the cell surface | Many common tablets work this way |
| Circulating protein or particle | Stops it forming or helps remove it | Lp(a) in the blood |
| The gene's RNA message | Reduces how much protein is made | RNA medicines aimed at *LPA* |

- The type of target shapes the type of medicine: tablet (small molecule), antibody, or RNA medicine.

**Instructor notes**

Approved drugs act on a surprisingly small set of human proteins, about 667 in one comprehensive map, and about 70% of small-molecule drugs act through a few protein families: receptors (GPCRs), ion channels, kinases, and nuclear receptors ([Santos et al., Nature Reviews Drug Discovery, 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC6314433/)). Lp(a) does not fit these classic shapes: it is a large particle in the blood. Two strategies followed: reduce how much apo(a) the liver makes (RNA medicines such as SLN360), or stop the particle assembling. The oral small molecule muvalaplin blocks the first contact between apo(a) and apoB-100 and lowered Lp(a) in an early randomized trial ([Nicholls et al., JAMA, 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10463176/)). The lesson: "hard to drug" describes chemistry at a point in time, not a law of biology.

## Slide 16 — Hit, lead, candidate: why a lead must be optimized

**Slide text**

| Term | What it is | Typical state |
| --- | --- | --- |
| **Hit** | A molecule that showed activity against the target in a screen, confirmed on retesting | Weak, often with poor properties |
| **Lead** | A hit, or a chemical series, judged worth investing in | Active and improvable, but not yet a medicine |
| **Candidate** | The optimized lead chosen for preclinical development | Meets the target product profile on every property at once |

- Binding the target is not enough: a medicine must also reach the right tissue, stay long enough, avoid other proteins, be safe, and be manufacturable.
- **Lead optimization** is repeated rounds of changing the molecule to fix the weak properties without losing the strong ones.

*Invented example:*

| Property | Hit | Lead | Candidate |
| --- | --- | --- | --- |
| Potency (IC50; lower is stronger) | 5 µM | 200 nM | 5 nM |
| Selectivity over a related protein | 3× | 30× | > 1,000× |
| Half-life in rat | 15 min | 1 h | 6 h |
| hERG signal (heart-rhythm risk) | Strong | Moderate | None at relevant exposure |

**Instructor notes**

Students hear "lead" on the stage map and in the next slide's title, so define the words before the methods. The definitions follow [Hughes et al., Principles of early drug discovery, Br J Pharmacol, 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3058157/): screening finds hits; hit-to-lead work narrows them to a few promising chemical series (leads); lead optimization then improves those leads until one meets the profile needed to enter preclinical development. Exact thresholds differ by company, target, and disease; the numbers in the table are invented to show the direction of travel, not standards.

Why optimization is needed: a screen asks one question ("does it bind?"), but a medicine must pass many. A typical hit is too weak, so the dose would be too large; it may hit related proteins and cause side effects; it may be broken down by the liver in minutes or never absorbed; and it may block the hERG potassium channel, a known cause of dangerous heart rhythms. Early fixing is cheap: every property that is not fixed now becomes a reason to stop later, in animals or in patients, which links back to Session 1's failure reasons (lack of efficacy and toxicity).

The statistical point: properties trade off. A change that makes a molecule bind more strongly often makes it more fat-loving (lipophilic), which can worsen solubility, metabolism, and toxicity. So lead optimization is a multi-objective problem, not "maximize potency", which is why the data scientist's prediction models on the next slide predict several properties together. Ask the room: "If you could only improve one row of the table, which would you choose, and what might you lose?"

For the Lp(a) story, the same idea applies to a different modality. For an siRNA, the "hit" is an RNA sequence that silences *LPA* in cells; optimization then adjusts the sequence and its chemical modifications so it is stable in the body, reaches the liver, and does not silence other genes. Keep this general; SLN360's own optimization history is not public.

## Slide 17 — Designing the molecule: from hit to lead

**Slide text**

- Virtual screening: rank millions of compounds by predicted binding before buying or making any.
- QSAR models: predict activity and properties from molecular structure.
- Structure prediction: model the target's 3D shape to see where a molecule could fit.
- ADMET prediction: flag likely absorption, metabolism, and toxicity problems early.
- For Lp(a), the modality was siRNA: design means choosing target sequences on the *LPA* mRNA and screening the transcriptome for off-target matches.

**Instructor notes**

This is where the data scientist, often titled computational chemist, contributes most. Each cycle of lead optimization (previous slide) changes a molecule to improve potency, selectivity, and drug-like properties at the same time, which is a multi-objective prediction problem. Structure prediction became far more accessible with AlphaFold; AlphaFold 3 extended it to complexes with ligands and nucleic acids ([Abramson et al., Nature, 2024](https://www.nature.com/articles/s41586-024-07487-w)). Emphasize that the right methods depend on the modality: the list above is mostly about small molecules. For an siRNA, the "molecule" is a short RNA sequence, so lead optimization looks like bioinformatics: picking sequences that silence the target and checking that partial "seed" matches do not silence other genes, a known source of off-target effects ([Jackson et al., Nature Biotechnology, 2003](https://www.nature.com/articles/nbt831)). Do not describe how SLN360 itself was designed; that is not public.

## Slide 18 — From in silico to in vivo: testing predictions in the lab

**Slide text**

| Step | What it checks |
| --- | --- |
| Design (in silico) | Models propose and rank candidates |
| Make and test in vitro | Orthogonal assays confirm the hit is real, not an artifact |
| Confirm structure | X-ray, cryo-EM, or NMR shows the predicted binding mode |
| In vitro DMPK and safety | Metabolic stability, permeability, hERG and off-target panels |
| In vivo | Exposure, efficacy, and tolerability in animals |
| Learn | Results feed back into the next design round |

- Models produce hypotheses, not proof.

**Instructor notes**

The framing is adapted from a Sygnature Discovery [article on moving from in silico to in vivo](https://www.sygnaturediscovery.com/blog/from-in-silico-to-in-vivo-keeping-ai-honest-in-drug-development/), a contract research organization's view of the design–make–test–learn (DMTL) cycle. Its warnings are statistical problems the students already know. Selective publication of active compounds is selection bias; lab-to-lab variability is a batch effect; over-represented chemical series make the training data non-representative, so models generalize poorly to new chemistry; and models that fit spurious patterns are overfitted. Assay interference compounds that look active in many screens are a classic false-positive source ([Baell and Holloway, J Med Chem, 2010](https://doi.org/10.1021/jm901137j)), which is why a hit must be reproduced in an independent, orthogonal assay. Ask: "What is the test set for a model that proposes new molecules?" The honest answer is the next round of lab experiments.

## Slide 19 — Preclinical development: the nonclinical statistician

**Slide text**

| Preclinical work | Nonclinical statistics |
| --- | --- |
| GLP repeated-dose toxicity, usually in two species | Animal study design, randomization, group sizes |
| Safety pharmacology (heart, lungs, nervous system) | Dose-response modelling; no-observed-adverse-effect level (NOAEL) |
| DMPK and pharmacokinetics | Exposure modelling to support a starting human dose |
| CMC: manufacturing, assay validation, stability | Assay validation, stability and shelf-life analysis |

- Gate: IND/CTA → first-in-human (optional Phase 0, usually Phase I) → SLN360 Phase 1.

**Instructor notes**

Session 1 covered this stage from the business side (CROs, CDMOs, CMC). Here we look at its data. For a typical small molecule, repeated-dose toxicity studies in two species support early clinical trials, and safety pharmacology checks vital functions ([ICH M3(R2)](https://database.ich.org/sites/default/files/M3_R2__Guideline.pdf), [ICH S7A](https://database.ich.org/sites/default/files/S7A_Guideline.pdf)). These studies follow Good Laboratory Practice: prespecified protocols, traceable raw data, and quality assurance, much like GCP later. One classical route to the first human dose converts the animal NOAEL to a human-equivalent dose and divides by a safety factor ([FDA starting-dose guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/estimating-maximum-safe-starting-dose-initial-clinical-trials-therapeutics-adult-healthy-volunteers)). Ask a statistics question: is a NOAEL a good estimate, given that it depends on which doses were chosen and how many animals were in each group? Oligonucleotides such as siRNA have class-specific nonclinical safety considerations ([FDA draft guidance, 2024](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/nonclinical-safety-assessment-oligonucleotide-based-therapeutics)). Phase 0 is an optional exploratory study: very small, non-therapeutic doses in a few people to check human pharmacokinetics or target binding early, with a reduced preclinical package ([FDA Exploratory IND Studies](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/exploratory-ind-studies)). Most programs, SLN360 included, go straight to Phase I. Close the section with the handoff: from here, the clinical roles from the start of the session take over.

## Slide 20 — Biostatistician

**Slide text**

- Responsibility: align design and analysis with the clinical question.
- Outputs: design rationale, analysis plan, interpretation.
- Collaborators: clinicians, data management, programmers, RA.

**Instructor notes**

After the break we reach the trial itself, and the four clinical roles take over. Explain why endpoint timing, population, comparator, and missing-data considerations should enter before data collection. Point back to the public study's clinical question. Describe a statistician's contribution without claiming knowledge of specific SLN360 job assignments. The point is translating a medical question into evidence, not teaching the sample-size formula.

## Slide 21 — Data scientist

**Slide text**

- Responsibility: explore patterns and evaluate useful predictive/integrative approaches.
- Outputs: exploration, models, RWD feasibility estimates.
- Collaborators: clinical experts, statisticians, governance and engineers.

**Instructor notes**

Use a hospital dataset to ask whether enough potentially eligible patients exist for a proposed trial. A coding-based count is only a first estimate: eligibility details, geography, consent, and competing studies influence recruitability. A model predicting risk does not by itself estimate a treatment effect. RWD can inform design without automatically replacing a randomized comparison.

## Slide 22 — Statistical programmer

**Slide text**

- Responsibility: implement and check agreed data/analysis specifications.
- Outputs: standardized data, analysis-ready data, TFLs.
- Collaborators: biostatistician, data manager, standards specialists.

**Instructor notes**

Explain traceability: another person should be able to understand where an output came from and reproduce it. This is domain-aware work, not simply pressing “run.” Distinguish programmed output checks from QA's broader process responsibilities. Do not teach derivation code.

## Slide 23 — Data manager

**Slide text**

- Responsibility: support complete, consistent, usable observations.
- Outputs: collection specifications, queries, reconciled database.
- Collaborators: sites, CRAs, laboratories, statisticians and programmers.

**Instructor notes**

Give examples: a date before enrollment, incompatible units, or a missing scheduled lab. A database can be syntactically tidy while clinically questionable. The data manager coordinates resolution with the people who generated the observations; unresolvable missing values remain missing.

## Slide 24 — Handoffs and supporting roles

**Slide text**

- Show the [shared workflow](roles.md#shared-workflow).
- Governance: appropriate access and use.
- QA: reliable processes; RA: regulatory strategy and evidence expectations.

**Instructor notes**

Run the [missing-lab demonstration](roles.md#a-missing-laboratory-result-instructor-demonstration) in two or three minutes. Ask one question: “Who investigates the source, and who assesses the analysis impact?” Give the answer immediately after a few responses. Keep this a demonstration rather than a lengthy exercise or audit scenario.

## Slide 25 — Four forms of the same evidence journey

**Slide text**

| Stage | Purpose |
| --- | --- |
| Collected observations | What happened and what was measured |
| SDTM-style domains | Organize standardized clinical records |
| Analysis-ready data | Represent the planned analysis clearly |
| TFLs | Communicate results for review and decisions |

**Instructor notes**

Open [the synthetic-data guide](../../data/synthetic/README.md). Display two or three rows only: DM for participants, AE for events, VS for vital signs, LB for lab results. Follow the participant identifier across domains. Then show the small analysis layer and one TFL without teaching column derivations. CDISC describes SDTM and ADaM as different standards with different purposes. Our educational CSVs are simplified examples, not certified standard datasets. [CDISC SDTM](https://www.cdisc.org/standards/foundational/sdtm), [CDISC ADaM](https://www.cdisc.org/standards/foundational/adam)

## Slide 26 — Read a table, a figure, and a listing

**Slide text**

- Table: summarize a population or events.
- Figure: make a pattern over time visible.
- Listing: retain individual detail for review.

**Instructor notes**

Use the [TFL collection](../../tfl/README.md). Ask students to find the denominator in the safety table and the number observed at each figure visit. Explain why counting event records is different from counting participants with events. A listing is not a replacement for a summary. Label the invented study clearly before opening its outputs; do not call the invented arms SLN360 doses.

## Slide 27 — RWD informs trial feasibility

**Slide text**

- Start with an eligibility question.
- Check definitions, missingness, and coverage.
- Distinguish potentially eligible from actually recruitable.

**Instructor notes**

Invent a simple scenario verbally: a hospital code identifies 500 candidates, but only some have a recent Lp(a) measurement and satisfy the study criteria. Do not present invented numbers as research results. Ask what the data scientist can estimate and what requires clinical/site input. Mention access and permitted-use review before linking data. The lesson is appropriate use, not building a recruitment model.

## Recap and student topics

Three oral checks: (1) Can the data manager replace a missing measurement with zero? (2) Why does the observed association between high Lp(a) and heart disease not by itself validate Lp(a) as a target, and what did genetic evidence and Mendelian randomization add? (3) What does an eQTL tell you that a GWAS hit alone does not? See [answers](answers.md).

Assign the three [session-2 topics](presentations.md#after-session-2). If presentations were shorter than planned, use the recovered time for role questions or reading outputs rather than additional technical material.

## References for this session

Use the linked [CDISC SDTM](https://www.cdisc.org/standards/foundational/sdtm) and [ADaM](https://www.cdisc.org/standards/foundational/adam) pages, the [public-study card](case-study.md), and the preclinical-stage sources listed in the [source register](references.md). Professional-role examples are an illustrative teaching model, not claims about named employees.
