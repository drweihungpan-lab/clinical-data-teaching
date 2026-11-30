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

## Roles

See [roles.md](docs/teaching/roles.md) for responsibilities and outputs.

- **Biostatistician**: clinical-trial design and planned inference. Use for clinical work only; for laboratory and animal work, use *nonclinical statistician*.
- **Nonclinical statistician**: design and analysis of laboratory, animal, toxicology, and CMC studies. Avoid calling this role a "biostatistician" in course materials.
- **Data scientist**: exploration, modelling, and integration of additional data, in both discovery (molecules, screens) and clinical development (RWD, feasibility). In discovery the same role is often titled *AI/ML scientist*, *computational chemist*, or *cheminformatician*; the course uses **data scientist** and mentions those titles, rather than treating "AI scientist" as a separate role.
- **Bioinformatician**: processing and interpretation of genetic and omics data, mainly for target identification and validation.
- **Statistical programmer**: reproducible implementation of agreed clinical data and analysis specifications.
- **Data manager**: complete, consistent, usable clinical observations.

## Examples

- **SLN360**: the real, published Phase 1 study of an siRNA lowering Lp(a). The course's real drug-development anchor. Its target, **Lp(a)** (gene *LPA*), is the running example for target validation.
- **EDU-LPA-001**: the invented two-arm teaching dataset. Never call its arms SLN360 doses.
- **CardioLab Connect**: the fictional diagnostic product for Session 3.
