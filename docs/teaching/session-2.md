# Session 2 — Professional roles, clinical data, and AI

**Duration:** 120 minutes, including presentations and a ten-minute break. **Outcome:** explain the data roles along the development pipeline, what data processing each stage from target identification to first-in-human needs, and how clinical data and evidence move through development.

| Minutes | Content |
| --- | --- |
| 0–10 | Take-home presentations: why did these trials stop? |
| 10–30 | Roles along the pipeline: early-stage and clinical roles, shared workflow |
| 30–55 | Before the trial: data work from target identification to first-in-human |
| 55–75 | Conceptual SDTM/analysis/TFL demonstration |
| 75–85 | Break |
| 85–115 | RWD feasibility and two AI cases |
| 115–120 | Recap, checks, and next topic choices |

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

Use the [role reference](roles.md) as a handout. State that these are typical responsibilities, not impermeable boundaries. Software preferences differ by team; neither SAS nor Python defines a profession. Students should recognize the task and output before they recognize the tool. The data scientist appears in both columns on purpose: the same skills apply to molecules in discovery and to patient records in clinical development. The next slide covers the left column; the four clinical roles follow.

## Slide 2 — Early-stage roles

**Slide text**

| Role | Main question | Typical outputs |
| --- | --- | --- |
| Bioinformatician | Which genes or pathways drive the disease? | Processed omics data, target evidence, enrichment and network analyses |
| Data scientist (in discovery, often titled AI/ML scientist or computational chemist) | Which molecules should we make and test next? | Screening rankings, property and ADMET predictions, generative designs |
| Nonclinical statistician | Is this lab or animal result real, and what dose is safe to start with? | Study designs, dose-response and toxicity analyses, assay validation, first-dose rationale input |

**Instructor notes**

Titles vary more in discovery than in clinical development: the same work may sit under bioinformatics, computational biology, cheminformatics, or an "AI" team. Teach the task, not the title. The nonclinical statistician is distinct from the clinical biostatistician: the units are animals, wells, plates, and batches rather than patients, and the main regulatory frameworks are GLP and ICH safety and quality guidelines rather than GCP. Many statistics graduates start in exactly these roles, so it is worth naming them. Most early-stage roles hand off before the first patient is dosed; the clinical roles take over from there.

## Slide 3 — Biostatistician

**Slide text**

- Responsibility: align design and analysis with the clinical question.
- Outputs: design rationale, analysis plan, interpretation.
- Collaborators: clinicians, data management, programmers, RA.

**Instructor notes**

Explain why endpoint timing, population, comparator, and missing-data considerations should enter before data collection. Point back to the public study's clinical question. Describe a statistician's contribution without claiming knowledge of specific SLN360 job assignments. The point is translating a medical question into evidence, not teaching the sample-size formula.

## Slide 4 — Data scientist

**Slide text**

- Responsibility: explore patterns and evaluate useful predictive/integrative approaches.
- Outputs: exploration, models, RWD feasibility estimates.
- Collaborators: clinical experts, statisticians, governance and engineers.

**Instructor notes**

Use a hospital dataset to ask whether enough potentially eligible patients exist for a proposed trial. A coding-based count is only a first estimate: eligibility details, geography, consent, and competing studies influence recruitability. A model predicting risk does not by itself estimate a treatment effect. RWD can inform design without automatically replacing a randomized comparison.

## Slide 5 — Statistical programmer

**Slide text**

- Responsibility: implement and check agreed data/analysis specifications.
- Outputs: standardized data, analysis-ready data, TFLs.
- Collaborators: biostatistician, data manager, standards specialists.

**Instructor notes**

Explain traceability: another person should be able to understand where an output came from and reproduce it. This is domain-aware work, not simply pressing “run.” Distinguish programmed output checks from QA's broader process responsibilities. Do not teach derivation code.

## Slide 6 — Data manager

**Slide text**

- Responsibility: support complete, consistent, usable observations.
- Outputs: collection specifications, queries, reconciled database.
- Collaborators: sites, CRAs, laboratories, statisticians and programmers.

**Instructor notes**

Give examples: a date before enrollment, incompatible units, or a missing scheduled lab. A database can be syntactically tidy while clinically questionable. The data manager coordinates resolution with the people who generated the observations; unresolvable missing values remain missing.

## Slide 7 — Handoffs and supporting roles

**Slide text**

- Show the [shared workflow](roles.md#shared-workflow).
- Governance: appropriate access and use.
- QA: reliable processes; RA: regulatory strategy and evidence expectations.

**Instructor notes**

Run the [missing-lab demonstration](roles.md#a-missing-laboratory-result-instructor-demonstration) in two or three minutes. Ask one question: “Who investigates the source, and who assesses the analysis impact?” Give the answer immediately after a few responses. Keep this a demonstration rather than a lengthy exercise or audit scenario.

## Slide 8 — Before the trial: the stage map

**Slide text**

| Stage | Main activities | Milestone at the end | Data roles most involved |
| --- | --- | --- | --- |
| Target identification and validation | Disease associations, in vitro/in vivo evidence, literature and competitor analysis | Validated target | Bioinformatician, statistician |
| Hit identification to lead optimization | In silico/in vitro screening, compound design and synthesis, efficacy, DMPK and safety assays | Preclinical candidate | Data scientist (AI/ML), bioinformatician |
| Preclinical development | Non-GLP/GLP safety and toxicity studies, advanced DMPK, CMC | Clinical candidate → IND/CTA | Nonclinical statistician |

- Ask the room: which row would you want to work in, and why?

**Instructor notes**

The stages are adapted from Angelini Pharma's [What is preclinical research?](https://www.angelinipharma.com/media/snoplmrm/what-is-preclinical-research.pdf) infographic. Our slide is redrawn, not a copy of their graphic. Each milestone is a decision gate: the program stops unless the evidence supports the next, more expensive stage. Take a quick show of hands on the question and note that each row needs a different kind of statistics. This connects to Session 1's opening: Dr. Lin's mouse result sits somewhere inside the first row, and everything in this table still has to happen before the first patient. Then follow one real target, Lp(a), through the rows.

## Slide 9 — Target identification: the data

**Slide text**

| Data | Typical processing | Question it helps answer |
| --- | --- | --- |
| Human genetics (GWAS, biobanks) | QC, association testing, fine-mapping, Mendelian randomization | Does variation in this gene change disease risk? |
| Expression atlases and RNA-seq | Normalization, differential expression, tissue specificity | Where and when is the gene expressed? |
| Proteomics and metabolomics | Batch correction, differential abundance, pathway and network analysis | Is the protein or pathway altered in disease? |
| CRISPR/RNAi screens | Hit calling, false-discovery control | What happens to cells when the gene is switched off? |
| Literature, patents, competitor pipelines | Text mining, curated databases | Is the target new, and who else is working on it? |

**Instructor notes**

This is the bioinformatician's main territory. Name public resources rather than tools: the [GWAS Catalog](https://www.ebi.ac.uk/gwas/) for published genetic associations, [GTEx](https://gtexportal.org/home/) for normal-tissue expression, and the [Open Targets Platform](https://platform.opentargets.org/), which integrates genetics, expression, literature, and drug evidence into target–disease scores. Statistics students already know the core problems: multiple testing across 20,000 genes, batch effects, confounding, and the difference between association and cause. Why the investment is worth it: drug mechanisms with human genetic support had about 2.6 times the probability of clinical success of those without it ([Minikel et al., Nature, 2024](https://www.nature.com/articles/s41586-024-07316-0)), building on an earlier estimate of roughly double ([Nelson et al., Nature Genetics, 2015](https://www.nature.com/articles/ng.3314)). This is a retrospective, observational estimate across programs, not a guarantee for any one target.

## Slide 10 — Validating a real target: Lp(a)

**Slide text**

- Observation: people with high Lp(a) have more heart attacks. Is this cause or correlation?
- Genetics: variants in the *LPA* gene raise Lp(a) levels and coronary risk.
- Mendelian randomization: genes are assigned at conception, like a natural randomized trial.
- Result: a 10 mg/dL lower genetically predicted Lp(a) was associated with 5.8% lower coronary heart disease risk.
- Design implication: large absolute reductions, about 100 mg/dL, may be needed for a meaningful benefit.

**Instructor notes**

This is the statistician's moment in discovery. Observational studies linked Lp(a) to cardiovascular disease, but confounding could not be excluded. Genetic studies showed that *LPA* variants associated with higher Lp(a) were also associated with coronary disease ([Clarke et al., NEJM, 2009](https://doi.org/10.1056/NEJMoa0902604); [Kamstrup et al., JAMA, 2009](https://doi.org/10.1001/jama.2009.801)). Because alleles are allocated at conception, they are less exposed to lifestyle confounding and reverse causation; that is the logic of Mendelian randomization, with its own assumptions (the variant must affect disease only through Lp(a)). [Burgess et al., JAMA Cardiology, 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6481553/) estimated the 5.8% figure and concluded that reductions of approximately 100 mg/dL might be needed to match the benefit of lowering LDL-C by 1 mmol/L. That last sentence is a trial-design input: it tells developers that modest lowering is unlikely to be enough, which is one reason potent approaches such as siRNA attracted interest. SLN360, the course's Phase 1 example, measured exactly this biomarker. Do not claim knowledge of Silence Therapeutics' internal target-selection process; the genetic evidence is public, the company's decision-making is not.

## Slide 11 — From hit to lead: where AI and data science help most

**Slide text**

- Virtual screening: rank millions of compounds by predicted binding before buying or making any.
- QSAR and machine learning: predict activity and properties from molecular structure.
- Structure prediction and generative design: propose new molecules that fit the target.
- ADMET prediction: flag likely absorption, metabolism, and toxicity problems early.
- For Lp(a), the modality was siRNA: design means choosing target sequences on the *LPA* mRNA and screening the transcriptome for off-target matches.

**Instructor notes**

This is where the data scientist, often titled AI/ML scientist or computational chemist, contributes most. Each cycle of "lead optimization" changes a molecule to improve potency, selectivity, and drug-like properties at the same time, which is a multi-objective prediction problem. Structure prediction became far more accessible with AlphaFold; AlphaFold 3 extended it to complexes with ligands and nucleic acids ([Abramson et al., Nature, 2024](https://www.nature.com/articles/s41586-024-07487-w)). Emphasize that the right methods depend on the modality: the list above is mostly about small molecules. For an siRNA, the "molecule" is a short RNA sequence, so lead optimization looks like bioinformatics: picking sequences that silence the target and checking that partial "seed" matches do not silence other genes, a known source of off-target effects ([Jackson et al., Nature Biotechnology, 2003](https://www.nature.com/articles/nbt831)). Do not describe how SLN360 itself was designed; that is not public. The AI block later in this session returns to rentosertib, a published example where AI supported target prioritization and molecule design.

## Slide 12 — From in silico to in vivo: keeping AI honest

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

The framing is adapted from Sygnature Discovery's [From in silico to in vivo: keeping AI honest in drug development](https://www.sygnaturediscovery.com/blog/from-in-silico-to-in-vivo-keeping-ai-honest-in-drug-development/), a contract research organization's view of the design–make–test–learn (DMTL) cycle. Its warnings are statistical problems the students already know. Selective publication of active compounds is selection bias; lab-to-lab variability is a batch effect; over-represented chemical series make the training data non-representative, so models generalize poorly to new chemistry; and models that fit spurious patterns are overfitted. Assay interference compounds that look active in many screens are a classic false-positive source ([Baell and Holloway, J Med Chem, 2010](https://doi.org/10.1021/jm901137j)), which is why a hit must be reproduced in an independent, orthogonal assay. Ask: "What is the test set for an AI model that designs new molecules?" The honest answer is the next round of lab experiments.

## Slide 13 — Preclinical development: the nonclinical statistician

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

## Slide 14 — Four forms of the same evidence journey

**Slide text**

| Stage | Purpose |
| --- | --- |
| Collected observations | What happened and what was measured |
| SDTM-style domains | Organize standardized clinical records |
| Analysis-ready data | Represent the planned analysis clearly |
| TFLs | Communicate results for review and decisions |

**Instructor notes**

Open [the synthetic-data guide](../../data/synthetic/README.md). Display two or three rows only: DM for participants, AE for events, VS for vital signs, LB for lab results. Follow the participant identifier across domains. Then show the small analysis layer and one TFL without teaching column derivations. CDISC describes SDTM and ADaM as different standards with different purposes. Our educational CSVs are simplified examples, not certified standard datasets. [CDISC SDTM](https://www.cdisc.org/standards/foundational/sdtm), [CDISC ADaM](https://www.cdisc.org/standards/foundational/adam)

## Slide 15 — Read a table, a figure, and a listing

**Slide text**

- Table: summarize a population or events.
- Figure: make a pattern over time visible.
- Listing: retain individual detail for review.

**Instructor notes**

Use the [TFL collection](../../tfl/README.md). Ask students to find the denominator in the safety table and the number observed at each figure visit. Explain why counting event records is different from counting participants with events. A listing is not a replacement for a summary. Label the invented study clearly before opening its outputs; do not call the invented arms SLN360 doses.

## Slide 16 — RWD informs trial feasibility

**Slide text**

- Start with an eligibility question.
- Check definitions, missingness, and coverage.
- Distinguish potentially eligible from actually recruitable.

**Instructor notes**

Invent a simple scenario verbally: a hospital code identifies 500 candidates, but only some have a recent Lp(a) measurement and satisfy the study criteria. Do not present invented numbers as research results. Ask what the data scientist can estimate and what requires clinical/site input. Mention access and permitted-use review before linking data. The lesson is appropriate use, not building a recruitment model.

## Slide 17 — AI can help discovery; human evidence remains necessary

**Slide text**

- Target hypotheses and molecule proposals are inputs to experiments.
- Experimental and clinical studies address different questions.
- Discovery speed and patient benefit require different evidence.

**Instructor notes**

Use the two [source-checked case cards](../research/ai-drug-development.md). SLN360 remains our trial-workflow example; we are not claiming it was discovered by AI. Point back to Slide 12: these cases show what happens after the design–make–test–learn loop hands a candidate to clinical development. In the next slides, compare evidence levels and limitations rather than algorithms or marketing language.

## Slide 18 — Milestone: rentosertib

**Slide text**

- AI supported target prioritization and molecular design.
- The program reached a published randomized phase 2a study.
- Encouraging results are a reason to investigate further, not proof of approval.

**Instructor notes**

Keep clinical details in the optional research note. Explain that a randomized drug comparison does not randomize the discovery process: it cannot establish that AI discovers better drugs than conventional research. Small, short studies leave efficacy durability and safety questions. [Discovery paper](https://www.nature.com/articles/s41587-024-02143-0), [phase 2a report](https://www.nature.com/articles/s41591-025-03743-2)

## Slide 19 — Setback: DSP-1181

**Slide text**

- An AI-assisted discovery collaboration reached phase I.
- The sponsor subsequently disclosed discontinuation.
- The public disclosure does not identify which expected criteria were unmet.

**Instructor notes**

Teach the boundary of public evidence. Do not state that the candidate failed to improve OCD symptoms, that toxicity caused the stop, or that AI caused failure. The selected historical disclosure supports a narrower statement about development stopping after phase I results. [Initial announcement](https://www.sumitomo-pharma.com/news/20200130.html), [January 2022 presentation, slide 15](https://www.sumitomo-pharma.com/ir/library/presentation/assets/pdf/eir20220131.pdf)

## Recap and student topics

Three oral checks: (1) Can the data manager replace a missing measurement with zero? (2) Does one progressing and one discontinued AI program establish an industry-wide success rate? (3) Why does the observed association between high Lp(a) and heart disease not by itself validate Lp(a) as a target, and what did genetic evidence and Mendelian randomization add? See [answers](answers.md).

Assign the three [session-2 topics](presentations.md#after-session-2). If presentations were shorter than planned, use the recovered time for role questions or reading outputs rather than additional technical material.

## References for this session

Use the linked [CDISC SDTM](https://www.cdisc.org/standards/foundational/sdtm) and [ADaM](https://www.cdisc.org/standards/foundational/adam) pages, the [public-study card](case-study.md), the primary sources in [the AI research note](../research/ai-drug-development.md), and the preclinical-stage sources listed in the [source register](references.md). Professional-role examples are an illustrative teaching model, not claims about named employees.
