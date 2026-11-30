# Roles: responsibilities, outputs, and handoffs

This is a teaching model, not a universal organizational chart. Titles and task allocation vary; a small biotech may combine roles, while a sponsor and CRO may divide them. Tool choice does not define a profession. The sponsor and investigator retain applicable oversight responsibilities when activities are delegated. [ICH E6(R3) overview](https://admin.ich.org/sites/default/files/inline-files/ICH_E6%28R3%29_Step%204_Presentation_2025_0123.pdf)

## Four core roles

| Role | Main question | Typical outputs | Main collaborators |
| --- | --- | --- | --- |
| Biostatistician | What design and analysis can answer the clinical question? | Statistical protocol input, sample-size rationale, analysis plan, interpretation | Clinical team, data manager, programmer, RA |
| Data scientist | What can additional or exploratory data tell us, and what should we investigate next? | Exploration, feasibility estimates, predictive models, RWD analyses | Clinical experts, biostatistician, governance, engineering |
| Statistical programmer | Can the planned analysis be implemented reproducibly and traced to source data? | Standardized/analysis datasets, TFLs, code and output checks | Biostatistician, data manager, standards specialists |
| Data manager | Are collected observations complete enough, consistent, and usable for the planned study? | Data-collection specification, validation/query workflow, reconciliation and cleaned database | Sites, CRA, lab/vendor teams, biostatistician, programmer |

Biostatisticians work on trial design and planned inference; data scientists often work on exploration or RWD informing design. Both can contribute to either. Statistical programming involves domain reasoning, not merely executing software. Data managers cannot invent values that sites never collected.

## Early-stage roles: discovery to first-in-human

These roles do most of their work before the first participant is dosed (see [Session 2, slides 8–13](session-2.md#slide-8--before-the-trial-the-stage-map)). Titles vary more than in clinical development; recognize the task, not the title.

| Role | Main question | Typical outputs | Main collaborators |
| --- | --- | --- | --- |
| Bioinformatician | Which genes, proteins, or pathways drive the disease, and what does the evidence say about this target? | Processed genetic and omics data, differential-expression and enrichment analyses, target evidence summaries | Biologists, geneticists, data scientists, statisticians |
| Data scientist (in discovery often titled AI/ML scientist, computational chemist, or cheminformatician) | Which molecules should be made and tested next? | Virtual-screening rankings, activity and ADMET predictions, generative designs, models updated after each design–make–test–learn cycle | Medicinal chemists, biologists, structural biologists, bioinformaticians |
| Nonclinical statistician | Is this laboratory or animal result reliable, and what does it imply for safety and the first human dose? | Animal and assay study designs, dose-response and toxicity analyses, assay validation, stability and shelf-life analyses, input to the starting-dose rationale | Toxicologists, pharmacologists, CMC and analytical scientists, QA |

The data scientist appears in both lists: the same skills apply to molecules in discovery and to patient or real-world data in clinical development. The nonclinical statistician is distinct from the clinical biostatistician. The experimental units are animals, wells, plates, and batches rather than patients, and the work follows Good Laboratory Practice and ICH safety and quality guidelines rather than GCP. Most early-stage roles hand off to the clinical roles at the IND/CTA gate, though bioinformaticians and nonclinical statisticians often continue supporting biomarker and manufacturing questions during trials.

## Supporting roles: recognize the interface

| Role | Practical responsibility | Example contribution |
| --- | --- | --- |
| Data governance | Agree data ownership/stewardship, permitted uses, access, definitions, and lifecycle | Determines who may access linked hospital data and for what purpose |
| Quality assurance (QA) | Assess and support reliable quality processes and adherence to agreed procedures | Reviews whether issue handling and controls are effective |
| Regulatory affairs (RA) | Plan regulatory strategy, coordinate authority interactions, and organize submissions | Clarifies what evidence the product claim and pathway require |
| Investigator and site team | Conduct the study locally and make clinical assessments under the protocol | Record the visit and investigate a missing sample |
| Clinical research associate (CRA) | Monitor study conduct and support site follow-up | Follows up the data query with the site |
| Clinical operations | Coordinate delivery across sites, vendors, and study activities | Resolves a laboratory-shipping problem |

Data governance is a set of responsibilities that can span teams, not necessarily a single job. Privacy, legal, information-security, and medical/safety specialists are collaborators rather than duties automatically owned by a statistician.

## Shared workflow

```mermaid
flowchart LR
    Q[Clinical question] --> D[Protocol and design]
    D --> C[Site and laboratory observations]
    C --> M[Data management and queries]
    M --> S[Standardized data]
    S --> A[Analysis-ready data]
    A --> T[Tables figures listings]
    T --> I[Interpretation and development decision]
    B[Biostatistician] -.-> D
    B -.-> A
    B -.-> I
    P[Statistical programmer] -.-> S
    P -.-> A
    P -.-> T
    R[Data scientist and RWD] -.-> Q
    R -.-> D
    G[Governance QA and RA] -.-> D
    G -.-> M
    G -.-> I
```

The arrows are explanatory handoffs; they are not an exhaustive responsibility matrix or a claim that work occurs only once. Data queries may return to the site; analysis requirements should influence collection design before recruitment starts.

## A missing laboratory result: instructor demonstration

1. Show the missing day-30 Lp(a) record for **EDU-LPA-007** in the synthetic LB file. A blank result is not zero.
2. The data manager detects it and asks the site/lab to establish whether the sample was taken, processed, or lost. The CRA or operations team helps follow up. Clinical staff assess any patient-safety implications.
3. If no valid result exists, preserve its missing status and reason. The programmer applies the agreed rules and makes denominators visible; the biostatistician considers the implications for the clinical question and planned analysis.
4. Governance controls who sees patient-linked source information. QA examines recurring process failures; RA may need the consequences explained if they affect the evidence package. Not every individual query requires a QA audit or an RA decision.

This fictional scenario describes typical collaboration; it does not attribute those activities to specific people in the SLN360 trial.
