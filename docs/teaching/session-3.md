# Session 3 — Diagnostics and the EU data context

**Duration:** 120 minutes, including presentations and a ten-minute break. **Outcome:** distinguish a diagnostic evidence question from a treatment question, and recognize privacy, security, and data-access interfaces.

| Minutes | Content |
| --- | --- |
| 0–30 | Three student presentations |
| 30–55 | Drug versus diagnostic product; a device's route to market |
| 55–65 | Break |
| 65–85 | Four-framework map |
| 85–100 | Cross-team scenario |
| 100–120 | Final synthesis, post-class survey, optional topics |

The named frameworks provide supporting context. Keep the explanation tied to what a statistician needs to ask and whom to involve.

## Slide 1 — From changing biology to measuring it

**Slide text**

- A drug trial asks about the effects of an intervention.
- A diagnostic product makes a measurement or information claim.
- The product claim determines the evidence question.

**Instructor notes**

Introduce [CardioLab Connect](case-study.md#separate-fictional-diagnostic-product), a fictional Lp(a) assay and result portal. It is separate from SLN360. Explain the difference between measuring a biomarker and demonstrating that a treatment changes patient outcomes. A test that reports a concentration does not automatically have evidence to claim it predicts a future event or identifies responders to a particular drug.

## Slide 2 — A new device: classify before designing studies

**Slide text**

- Scenario: an inventor builds a laboratory machine that detects Lp(a) in blood better than current tests.
- There is no Phase I–III. The intended use sets the device class; the class sets the submission and the evidence.

| FDA class | Risk | Examples | Controls | Usual route to market |
| --- | --- | --- | --- | --- |
| I | Lowest | Bandages, handheld surgical instruments | General controls | Often exempt from premarket notification |
| II | Moderate | CT scanners, catheters, infusion pumps | General and special controls | 510(k): substantial equivalence to a legally marketed predicate |
| III | Highest | Pacemakers, orthopedic implants, artificial heart valves | General controls and premarket approval | PMA: the manufacturer's own evidence of safety and effectiveness |

**Instructor notes**

Use the US FDA pathway as a contrast with the drug trial phases from Sessions 1 and 2, then return to the EU frameworks. FDA has classified about 1,700 generic device types into 16 specialty panels; each regulation in 21 CFR Parts 862–892 names the device, its class, and a three-letter product code. Classification depends on the intended use and indications for use, so "detects blood better" is not yet a claim: ask what is measured, in which specimen, for whom, and for what decision. A machine testing blood samples is an in vitro diagnostic (IVD); a sensor detecting bleeding inside the body is a different device type. When no predicate fits and the risk is low to moderate, De Novo classification is the alternative to 510(k); a 513(g) request asks FDA how it would classify a device. Do not assign the fictional device a class; have students say which facts they would look up in the classification database. An industry guide estimates that about 47% of devices are Class I, 43% Class II, and 10% Class III: most devices are not life-sustaining implants. [FDA: classify your medical device](https://www.fda.gov/medical-devices/overview-device-regulation/classify-your-medical-device), [Sanner/Gilero device classification guide (2025)](https://www.sanner-group.com/insights/blog/a-guide-into-medical-device-classifications/)

## Slide 3 — FDA and EU: same idea, different classes

**Slide text**

| Risk | US FDA | EU MDR (most devices) | EU IVDR (tests on samples) |
| --- | --- | --- | --- |
| Lowest | Class I | Class I (sub-classes Is sterile, Im measuring, Ir reusable surgical) | Class A |
| Low to medium | Class II | Class IIa | Class B |
| Medium to high | Class II | Class IIb | Class C |
| Highest | Class III | Class III | Class D |

- FDA: look up the device type's regulation; FDA clears (510(k), De Novo) or approves (PMA).
- EU: the manufacturer applies the classification rules to the intended purpose; a notified body assesses every class except the lowest.

**Instructor notes**

The rows are an approximate alignment for teaching, not an official equivalence: the same product can land in different classes in the two systems. FDA has three classes; the EU MDR has four (I, IIa, IIb, III), with class I split into Is, Im, and Ir when the device is sterile, measures, or is a reusable surgical instrument. The EU page explains that class IIa "refer[s] mainly to devices installed within the body in the short term" and class IIb to devices installed for 30 days or longer, so invasiveness and duration drive the rules (MDR Article 51 and Annex VIII). Under the MDR, plain class I devices are self-declared by the manufacturer; Is, Im, Ir and all higher classes need a notified body. The scenario's blood-test machine is an in vitro diagnostic, so in the EU it falls under the IVDR classes A–D, not the MDR classes; only non-sterile class A IVDs are self-declared. A notified body is a designated conformity-assessment organization, not a government agency like FDA. Keep this brisk: the point is that both systems are risk-based and the intended purpose decides the class. [EU UDI Helpdesk: medical device classification](https://webgate.ec.europa.eu/udi-helpdesk/en/other-relevant-information/medical-device-classification.html), [MDCG 2021-24 classification guidance](https://health.ec.europa.eu/document/download/cbb19821-a517-4e13-bf87-fdc6ddd1782e_en?filename=mdcg_2021-24_en.pdf), [IVDR](https://eur-lex.europa.eu/eli/reg/2017/746/oj/eng)

## Slide 4 — Device evidence: analytical, then clinical

**Slide text**

| Step | Question | Typical statistical work |
| --- | --- | --- |
| Pre-Submission | Will FDA accept the planned studies? | Prespecified endpoints, acceptance criteria |
| Analytical performance | Does the machine measure accurately and reliably? | Precision, method comparison, detection limit, linearity, interference |
| Clinical performance | Do results work in the intended population? | Sensitivity/specificity or agreement against a reference standard |
| Submission | Which route: 510(k), De Novo, or PMA? | Study reports, prespecified analyses |
| After market | Does performance hold in routine use? | Complaint and adverse-event trends, change assessment |

**Instructor notes**

A claim of "better" detection needs a prespecified head-to-head comparison against the current standard test, not only good performance on its own. Statistical questions students already recognize: sample size for sensitivity and specificity, choice of reference standard, spectrum of patients, agreement (Bland–Altman plots, Deming regression), and where variation comes from. A significant-risk device study needs an approved Investigational Device Exemption (IDE) under 21 CFR 812; many IVD studies on leftover or noninvasively collected specimens are exempt when results are not used for diagnosis without confirmation, but ethics review still applies. Keep this at the level of "which question, which collaborator": RA owns the pathway decision. If the product later adds an algorithm, such as a risk score, the software itself can be a device: the IMDRF SaMD framework (N12, 2014) groups software into four risk categories (I–IV) by the seriousness of the condition and whether the output treats or diagnoses, drives, or informs clinical management. These categories are not legal classes. Slide 7 shows that the EU (IVDR) uses the same three evidence ideas. [21 CFR 812](https://www.ecfr.gov/current/title-21/part-812), [IMDRF SaMD N12](https://www.imdrf.org/documents/software-medical-device-possible-framework-risk-categorization-and-corresponding-considerations)

## Slide 5 — Devices have three stages, not four phases

**Slide text**

| Device stage | Purpose | Size | Drug counterpart |
| --- | --- | --- | --- |
| 1. Exploratory (first-in-human, feasibility or pilot) | Refine the device, procedure, intended population, and protocol | Very small, often 10 or fewer patients | Roughly Phases I–II |
| 2. Pivotal | Definitive evidence of safety and effectiveness for the intended use | Larger, statistically justified | Phase III |
| 3. Post-market | Rare adverse events, long-term effectiveness | Varies; interventional or observational | Phase IV |

- Device trials are not numbered like drug phases, and the stages are not a fixed sequence: a pivotal study need not follow a pilot study.
- Whether a trial is needed depends on class and pathway. US Class III (PMA) devices need clinical investigations; many Class I and II devices reach the market through 510(k) or an exemption without a new trial. In the EU, Class III and Class IIb implantable devices generally need clinical investigations.

**Instructor notes**

Answer the students' question directly: yes, three general stages, and the drug-phase column is only a rough analogy. FDA subdivides the exploratory stage into early feasibility (often before the design is final) and traditional feasibility (a near-final design, used to plan the pivotal study). Devices are simpler in that there is no dose-finding phase and studies are usually smaller; design changes between stages are expected. They are not always easier: a Class III implant can need a large pivotal trial. Distinguish a clinical investigation (a new study) from a clinical evaluation (the assessment of all clinical data, which every device needs and which can use existing data). For a blood-test machine like the scenario, the clinical evidence is usually a performance study on patient specimens, not an interventional trial, which is why analytical performance comes first on Slide 4. In the US, significant-risk device studies need FDA approval of an IDE and IRB approval before starting; some IVDs and low-risk devices are exempt. In the EU, clinical investigations are governed by MDR Articles 62–82. [Greenlight Guru: medical device clinical trials (updated 2026)](https://www.greenlight.guru/blog/medical-device-clinical-trials), [FDA: IDEs for early feasibility studies (2013)](https://www.fda.gov/media/81784/download)

## Slide 6 — Intended use comes before the analysis

**Slide text**

- What is measured, in whom, and for what purpose?
- Who uses the result, in which setting?
- What is the appropriate comparator and uncertainty?

**Instructor notes**

Use the case's numeric result delivered to healthcare professionals. Contrast that with an added individualized risk score: the statistical and evidence questions would change. Do not guess the device class or classify the portal solely because it shows medical data. [IVDR intended purpose and classification](https://eur-lex.europa.eu/eli/reg/2017/746/oj/eng)

## Slide 7 — IVDR: three evidence questions

**Slide text**

| Evidence area | Plain-language question |
| --- | --- |
| Scientific validity | Is the analyte meaningfully associated with the claimed clinical context? |
| Analytical performance | Does this test measure it appropriately? |
| Clinical performance | Do its results support the intended clinical purpose? |

**Instructor notes**

Use a repeatability example rather than teaching a full performance-study design. Students already know variation: now ask whether it comes from the sample, instrument, site, or measurement process. A known biomarker association is not evidence that a new assay measures accurately. Evidence requirements follow intended purpose. These concepts are summarized in [MDCG 2022-2](https://health.ec.europa.eu/system/files/2022-01/mdcg_2022-2_en.pdf); performance evaluation is addressed by [IVDR Article 56 and Annex XIII](https://eur-lex.europa.eu/eli/reg/2017/746/oj/eng).

## Slide 8 — GDPR: useful data are not automatically usable data

**Slide text**

- Health data need an appropriate purpose and processing arrangement.
- Coded data can still be personal data.
- Ask who may access which data and for what purpose.

**Instructor notes**

Keep legal articles off the teaching slide. Explain that applicable lawful-processing conditions must be established with the controller/privacy team; participant consent is not blanket permission for every future use. Pseudonymization is not the same as anonymization. The statistician can minimize requested variables and avoid exposing identities in outputs. [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng), [EDPB research guidance response](https://www.edpb.europa.eu/sites/default/files/files/file1/edpb_replyec_questionnaireresearch_final.pdf)

## Slide 9 — ISMS: protect confidentiality, integrity, availability

**Slide text**

- Confidentiality: appropriate people can access the data.
- Integrity: results and transformations remain trustworthy.
- Availability: authorized work can continue when needed.
- ISO/IEC 27001 is an ISMS reference, not clinical-performance evidence.

**Instructor notes**

Show familiar examples: controlled exports, versioned datasets, backup/recovery, and records of changes. Explain that an ISMS has a defined organizational scope. Do not teach certification, controls catalogs, or audit procedures. A certificate cannot establish that the assay is clinically useful. [ISO/IEC 27001 official overview](https://www.iso.org/standard/27001)

## Slide 10 — EU Data Act: access and interpretation

**Slide text**

- Some connected-product data have user-access and sharing rules.
- Establish which product, service, user, and data are involved.
- Data-access rights do not erase privacy requirements.

**Instructor notes**

Ask whether a communicating analyzer and its portal fall within relevant provisions; do not conclude merely from the word “connected.” Explain why units, timestamps, and provenance matter to someone receiving an authorized export. Do not equate all patient records or all derived scores with covered product data. The Act generally applies from 12 September 2025; a later date applies to the specified design obligation. Detailed applicability and dates are in the optional [research note](../research/eu-diagnostic-frameworks.md). [Commission explanation](https://digital-strategy.ec.europa.eu/en/factpages/data-act-explained), [Data Act](https://eur-lex.europa.eu/eli/reg/2023/2854/oj/eng)

## Slide 11 — One product, four questions

**Slide text**

```mermaid
flowchart TD
    P[Fictional Lp-a test and result portal]
    P --> E[IVDR: evidence for the intended purpose]
    P --> D[GDPR: appropriate personal-data processing]
    P --> S[ISMS: security risks and data integrity]
    P --> A[Data Act: applicable product-data access]
    E --> W[Statistical work: design and interpretation]
    D --> W
    S --> W
    A --> W
```

**Instructor notes**

This is a map of questions, not proof that every framework applies identically. Point to the collaborators: manufacturer/study team and RA for evidence strategy; controller/privacy team for processing; security owners for ISMS; relevant legal/product teams for access obligations. The statistician contributes evidence and interpretable data, not all legal determinations. EMA has specific device-related roles, but is not the general EU device regulator. [EMA device overview](https://www.ema.europa.eu/en/human-regulatory-overview/medical-devices)

## Slide 12 — A proposed new use

**Slide text**

- A data scientist proposes exploring hospital test results for recruitment feasibility.
- The biostatistician asks how eligibility is defined.
- Governance/privacy and security teams check access and use.
- Data management/programming teams make the authorized data interpretable.

**Instructor notes**

Use this as an instructor-led discussion. Ask what changes if the portal also proposes a clinical risk score. Keep the answer high-level: new use/claim, appropriate evidence, processing purpose, security and access scope. QA examines relevant quality processes; RA helps align the claim and pathway. Do not pretend this example settles classification or legal permission. This scenario connects the core roles rather than adding a compliance workshop.

## Slide 13 — Digital data add opportunities and practical questions

**Slide text**

- Remote participation changes collection logistics.
- Wearable/sensor data bring timing, missingness, and measurement questions.
- A stream is not automatically a validated endpoint.

**Instructor notes**

Spend only two or three minutes here to retain syllabus context. A patient's home measurement can miss data for technical and behavioral reasons. Device-version changes and time alignment can affect interpretation. Do not imply a consumer wearable, an IVD assay, and medical-device software share one classification or pathway. The course's main device case remains the diagnostic product.

## Final synthesis and survey

Ask: “A study suggests a biomarker change, one lab result is missing, and a related diagnostic team proposes a research export. Which questions belong to the core roles, what collaborators are needed, and what conclusions are still unsupported?” Allow about five minutes. Use the [answer guide](answers.md#final-integrative-discussion).

Two brief checks: (1) Is a coded test-result dataset necessarily anonymous? (2) Does an information-security certificate establish clinical performance? Then allow three to four minutes for the [post-class survey](post-class-survey.md). Offer [three optional follow-up topics](presentations.md#after-session-3) without scheduling a fourth class.

## References for this session

The [EU research note](../research/eu-diagnostic-frameworks.md) collects the official IVDR, GDPR, ISO, Data Act, EMA, and MDCG references and their applicability limits. Checked 2026-10-11. The FDA classification page (Slide 2), the Sanner/Gilero guide, the EU UDI Helpdesk classification page (Slide 3), and the Greenlight Guru clinical-trials article (Slide 5) were checked 2026-12-04. This lesson teaches role awareness and evidence questions; it does not determine obligations for a real product.
