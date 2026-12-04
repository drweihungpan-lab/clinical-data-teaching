# Session 3 — Devices, AI software, and the EU data context

**Duration:** 120 minutes, including presentations and a ten-minute break. **Outcome:** explain how a new diagnostic machine and AI software built on its measurement reach the market, and recognize the privacy, security, AI, and data-access questions around them.

| Minutes | Content |
| --- | --- |
| 0–50 | Five student AI presentations |
| 50–60 | Break |
| 60–75 | Question 1: a new machine's route to market |
| 75–87 | Question 2: AI software built on the measurement |
| 87–110 | Regulations: GDPR, ISMS, EU AI Act, EU Data Act |
| 110–120 | Closing checks, post-class survey, optional topics |

The two opening questions are posed to the class before any answer slide. The named frameworks provide supporting context: keep each explanation tied to what a statistician needs to ask and whom to involve.

## Opening — five AI presentations

Pick five students at random to present their [AI take-home exercise](presentations.md#after-session-2-take-home-exercise--where-can-ai-improve-drug-development). Each has up to 10 minutes, including one or two questions; use a visible timer so the block ends at 50 minutes. Give brief constructive feedback; presentations are ungraded.

As the talks run, note any AI idea whose output would inform a decision about an individual patient, such as a risk score or a diagnosis suggestion. Refer back to it at Question 2: the same idea, once it reaches patient care, can become regulated software.

## Slide 1 — Question 1: "I invented a better machine. How do I get it to market?"

**Slide text**

- Scenario: an inventor builds a laboratory machine that detects Lp(a) in blood better than current tests.
- Ask the room: Is this a drug trial? What must be true before anyone runs a study? Who decides which route it takes?

**Instructor notes**

Show only the question and take two or three minutes of ideas before revealing Slide 2. Use the answers to draw out two points that the rest of the block builds on.

First, a drug trial asks about the effects of an intervention; a diagnostic product makes a measurement or information claim, and that claim determines the evidence question. A test that reports a concentration does not automatically have evidence that it predicts a future event or identifies responders to a particular drug.

Second, intended use comes before the analysis. Prompt: What is measured, in which specimen? In whom, and in which setting? Who uses the result, for what decision? What is the right comparator? "Detects blood better" is not yet a claim. The case product is [CardioLab Connect](case-study.md#separate-fictional-diagnostic-product), a fictional Lp(a) assay and result portal, separate from SLN360. [IVDR intended purpose and classification](https://eur-lex.europa.eu/eli/reg/2017/746/oj/eng)

## Slide 2 — A new device: classify before designing studies

**Slide text**

- There is no Phase I–III. The intended use sets the device class; the class sets the submission and the evidence.

| FDA class | Risk | Examples | Controls |
| --- | --- | --- | --- |
| I | Lowest | Bandages, handheld surgical instruments | General controls |
| II | Moderate | CT scanners, catheters, infusion pumps | General and special controls |
| III | Highest | Pacemakers, orthopedic implants, artificial heart valves | General controls and premarket approval |

**Instructor notes**

Use the US FDA pathway as a contrast with the drug trial phases from Sessions 1 and 2, then return to the EU frameworks. FDA has classified about 1,700 generic device types into 16 specialty panels; each regulation in 21 CFR Parts 862–892 names the device, its class, and a three-letter product code. Classification depends on the intended use and indications for use. A machine testing blood samples is an in vitro diagnostic (IVD); a sensor detecting bleeding inside the body is a different device type. When no predicate fits and the risk is low to moderate, De Novo classification is the alternative to 510(k); a 513(g) request asks FDA how it would classify a device. Do not assign the fictional device a class; have students say which facts they would look up in the classification database. An industry guide estimates that about 47% of devices are Class I, 43% Class II, and 10% Class III: most devices are not life-sustaining implants. [FDA: classify your medical device](https://www.fda.gov/medical-devices/overview-device-regulation/classify-your-medical-device), [Sanner/Gilero device classification guide (2025)](https://www.sanner-group.com/insights/blog/a-guide-into-medical-device-classifications/)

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

## Slide 4 — A real example: Sysmex XN and XR blood analyzers

**Slide text**

- Hematology analyzers count and classify blood cells: the complete blood count (CBC) with white-cell differential, from a tube of whole blood. They are IVDs.

| | XN-Series | XR-Series (successor) |
| --- | --- | --- |
| On the market | Since the early 2010s | Europe and Japan since 2023; US clearance June 2025 |
| US FDA | **Class II**: 21 CFR 864.5220, automated differential cell counter (product code GKZ); 510(k) K112605 | **Class II**: same regulation and product code; 510(k) K250943 (XR-10) and K251371 (XR-20), cleared against the XN-Series as predicate |
| EU IVDR | Analyzer: **Class A** (Rule 5, an instrument made for IVD procedures); reagents, calibrators, and controls are classified separately | Same logic |

- Same machine, different picture: FDA classifies the device type (the cell counter as a whole) as Class II; the IVDR puts the instrument in Class A and the risk in the reagents and assays.

**Instructor notes**

These are real, cleared products, used because their regulatory records are public; the course's own device case stays fictional. Point out three things. First, the 510(k) predicate chain: the XR-Series reached the US market by showing substantial equivalence to the XN-Series, not by a new clinical trial; the evidence was mainly analytical performance and method comparison against the predicate (Slide 5). Second, the two systems slice risk differently: FDA regulates the automated cell counter as one Class II device type with special controls, while the IVDR classifies each product on its own, so the instrument is Class A under Rule 5(b) and each reagent, calibrator, and control follows its own rule. A plain diluent or buffer can also be Class A (Rule 5(a)); a reagent or control tied to a specific measurement typically falls to Rule 6, Class B, which needs a notified body. Non-sterile Class A instruments are self-declared by the manufacturer. Third, the analyzer's risk is low compared with what its results drive: an Lp(a) or blood-count result informs care, but a test for HIV in donated blood is Class D because an error spreads infection. Check the manufacturer's EU declaration of conformity or EUDAMED for a product's actual class; the analyzer row states the general rule, not a certificate. [FDA 510(k) K112605 (XN-Series)](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMN/pmn.cfm?ID=K112605), [FDA 510(k) K250943 (XR-10)](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K250943), [21 CFR 864.5220](https://www.ecfr.gov/current/title-21/section-864.5220), [Sysmex: XR-Series FDA clearance (2025)](https://www.sysmex.co.jp/en/news/2025/250626_03.html), [IVDR Annex VIII](https://eur-lex.europa.eu/eli/reg/2017/746/oj/eng)

## Slide 5 — Device evidence: analytical, then clinical

**Slide text**

| Step | Question | Typical statistical work |
| --- | --- | --- |
| Pre-Submission | Will FDA accept the planned studies? | Prespecified endpoints, acceptance criteria |
| ① Scientific validity | Is what we measure linked to the disease at all? (Is Lp(a) linked to heart disease?) | Literature and genetic evidence (Session 2); often no new study |
| ② Analytical performance | Does the machine measure it correctly? (Does it report the true Lp(a) level, every time?) | Precision, method comparison, detection limit, linearity, interference |
| ③ Clinical performance | Do the results help real patients as claimed? (Does the result correctly sort patients in the intended population?) | Sensitivity/specificity or agreement against a reference standard |
| Submission | Which route: 510(k), De Novo, or PMA? | Study reports, prespecified analyses |
| After market | Does performance hold in routine use? | Complaint and adverse-event trends, change assessment |

- ①–③ are the EU IVDR's three evidence questions. All three must be answered, and each needs its own evidence: a strong ① does not prove ② or ③.

**Instructor notes**

A claim of "better" detection needs a prespecified head-to-head comparison against the current standard test, not only good performance on its own. Statistical questions students already recognize: sample size for sensitivity and specificity, choice of reference standard, spectrum of patients, agreement (Bland–Altman plots, Deming regression), and where variation comes from: the sample, instrument, site, or measurement process. Walk through the three numbered rows with the Lp(a) machine. ① Scientific validity is about the analyte, not this machine: the link between Lp(a) and cardiovascular disease is already established (the Mendelian randomization evidence from Session 2), so the manufacturer can usually show it from published literature. ② Analytical performance is about this machine in the lab: does it measure Lp(a) close to the true value, the same result on repeat runs, across the measuring range, without interference from other substances in the blood? It is tested on samples, not on patient outcomes. ③ Clinical performance is about the results in the intended patients: does the reported level lead to the right classification (for example, above or below a risk threshold) when compared with a reference method or a clinical diagnosis? An analogy: ① says the thermometer measures something that matters for fever; ② says this thermometer reads the right temperature; ③ says its readings correctly identify the patients who have a fever. A known biomarker association (①) is not evidence that a new assay measures accurately (②), and an accurate assay (②) does not by itself show the result is useful for the intended purpose (③). A significant-risk device study needs an approved Investigational Device Exemption (IDE) under 21 CFR 812; many IVD studies on leftover or noninvasively collected specimens are exempt when results are not used for diagnosis without confirmation, but ethics review still applies. Keep this at the level of "which question, which collaborator": RA owns the pathway decision. The IVDR evidence concepts are summarized in [MDCG 2022-2](https://health.ec.europa.eu/system/files/2022-01/mdcg_2022-2_en.pdf); performance evaluation is addressed by [IVDR Article 56 and Annex XIII](https://eur-lex.europa.eu/eli/reg/2017/746/oj/eng). [21 CFR 812](https://www.ecfr.gov/current/title-21/part-812)

## Slide 6 — Devices have three stages, not four phases

**Slide text**

| Device stage | Purpose | Size | Drug counterpart |
| --- | --- | --- | --- |
| 1. Exploratory (first-in-human, feasibility or pilot) | Refine the device, procedure, intended population, and protocol | Very small, often 10 or fewer patients | Roughly Phases I–II |
| 2. Pivotal | Definitive evidence of safety and effectiveness for the intended use | Larger, statistically justified | Phase III |
| 3. Post-market | Rare adverse events, long-term effectiveness | Varies; interventional or observational | Phase IV |

- Device trials are not numbered like drug phases, and the stages are not a fixed sequence: a pivotal study need not follow a pilot study.
- Whether a trial is needed depends on class and pathway. US Class III (PMA) devices need clinical investigations; many Class I and II devices reach the market through 510(k) or an exemption without a new trial. In the EU, Class III and Class IIb implantable devices generally need clinical investigations.

**Instructor notes**

Answer the students' question directly: yes, three general stages, and the drug-phase column is only a rough analogy. FDA subdivides the exploratory stage into early feasibility (often before the design is final) and traditional feasibility (a near-final design, used to plan the pivotal study). Devices are simpler in that there is no dose-finding phase and studies are usually smaller; design changes between stages are expected. They are not always easier: a Class III implant can need a large pivotal trial. Distinguish a clinical investigation (a new study) from a clinical evaluation (the assessment of all clinical data, which every device needs and which can use existing data). For a blood-test machine like the scenario, the clinical evidence is usually a performance study on patient specimens, not an interventional trial, which is why analytical performance comes first on Slide 5. In the US, significant-risk device studies need FDA approval of an IDE and IRB approval before starting; some IVDs and low-risk devices are exempt. In the EU, clinical investigations are governed by MDR Articles 62–82. [Greenlight Guru: medical device clinical trials (updated 2026)](https://www.greenlight.guru/blog/medical-device-clinical-trials), [FDA: IDEs for early feasibility studies (2013)](https://www.fda.gov/media/81784/download)

## Slide 7 — Question 2: "I built an AI model on the measurement. How does it reach patients?"

**Slide text**

- Scenario: the CardioLab Connect team trains an AI model that combines the Lp(a) result with age, sex, LDL cholesterol, blood pressure, and smoking status, and shows clinicians a 10-year cardiovascular risk estimate.
- Ask the room: Is software a medical device? Does it follow the machine's route? What happens when the team retrains the model next year?

**Instructor notes**

Show only the question and take two or three minutes of ideas, linking back to any AI talk that proposed a patient-level prediction. The fictional model is described in the [case study](case-study.md#separate-fictional-diagnostic-product). The machine measured Lp(a); this software makes a new claim, an individual risk prediction, so the evidence question changes. Students often assume software is unregulated, or that it inherits the machine's clearance. Neither is safe: the software's own intended purpose decides.

## Slide 8 — Is the software a device, and how risky is it?

**Slide text**

| State of the condition | Treat or diagnose | Drive clinical management | Inform clinical management |
| --- | --- | --- | --- |
| Critical | IV | III | II |
| Serious | III | II | I |
| Non-serious | II | I | I |

- Software as a Medical Device (SaMD): software intended for a medical purpose that is a device on its own, without being part of hardware.
- IMDRF risk categories (I lowest, IV highest) come from the condition and the significance of the output. They are not legal classes.
- EU: guidance MDCG 2019-11 decides whether software is a device and whether the MDR or the IVDR applies. US: a device software function, unless it meets FDA's clinical decision support criteria.

**Instructor notes**

Let students place the risk model in the grid: it informs or drives clinical management of a serious condition. Do not settle the answer; ask what would move it (for example, a claim that the score decides who receives a drug). In the EU, MDCG 2019-11 (Rev.1, June 2025) explains that software whose information comes only from IVD data is IVD software under the IVDR; software that also uses non-IVD inputs falls under the IVDR when its intended purpose is substantially driven by the IVD data, and otherwise under the MDR, where Rule 11 classifies decision-informing software as class IIa or higher. This model combines a lab result with blood pressure and history, so which regulation applies is a real question for RA, not a classroom answer. Rev.1 also names AI software used for medical purposes "medical device AI" (MDAI). In the US, FDA's clinical decision support guidance excludes some clinician-facing software from the device definition; for a new AI risk model with no suitable predicate, De Novo is the usual route to consider. RA owns these determinations. [IMDRF SaMD N12 (2014)](https://www.imdrf.org/documents/software-medical-device-possible-framework-risk-categorization-and-corresponding-considerations), [MDCG 2019-11 Rev.1](https://health.ec.europa.eu/latest-updates/update-mdcg-2019-11-rev1-qualification-and-classification-software-regulation-eu-2017745-and-2025-06-17_en)

## Slide 9 — AI model: evidence and change control

**Slide text**

| Evidence (IMDRF clinical evaluation) | Question | Typical statistical work |
| --- | --- | --- |
| Valid clinical association | Are the inputs associated with the predicted outcome? | Literature, cohort, and genetic evidence (Session 2) |
| Analytical (technical) validation | Does the software compute correctly and reliably from its inputs? | Verification against a reference implementation, handling of input errors and missing inputs |
| Clinical validation | Does the output predict well in the intended population? | External validation: discrimination, calibration, subgroup performance, prespecified |
| After launch | Does performance hold, and how may the model change? | Drift monitoring; locked versus adaptive model; planned change control |

- The three rows mirror the IVDR's scientific validity, analytical performance, and clinical performance.
- A model is "locked" when its outputs do not change after release; retraining is a change to a regulated device.

**Instructor notes**

This is familiar statistical ground: separate training, tuning, and test data; validate externally on patients from other sites and periods; report calibration as well as the C-statistic; check performance across sex, age, and ancestry groups, since Lp(a) levels differ by ancestry. A high accuracy on the developer's own test set is not clinical validation. For changes, FDA's final guidance (December 2024) lets a manufacturer include a Predetermined Change Control Plan (PCCP) in its submission: a described set of planned model modifications, how they will be validated, and their impact assessment, so that each listed change does not need a new submission. In the EU, a significant change goes back through the manufacturer's change assessment and, where required, the notified body. After launch, monitor input distributions and outcome performance for drift. [IMDRF SaMD clinical evaluation (N41)](https://www.imdrf.org/docs/imdrf/final/technical/imdrf-tech-170921-samd-n41-clinical-evaluation_1.pdf), [FDA PCCP final guidance notice (2024)](https://www.govinfo.gov/content/pkg/FR-2024-12-04/html/2024-28361.htm)

## Slide 10 — GDPR: useful data are not automatically usable data

**Slide text**

- Health data need an appropriate purpose and processing arrangement.
- Coded data can still be personal data.
- Ask who may access which data and for what purpose; training an AI model is a purpose too.

**Instructor notes**

Keep legal articles off the teaching slide. Explain that applicable lawful-processing conditions must be established with the controller/privacy team; participant consent is not blanket permission for every future use, including reusing portal results to train the Question 2 model. Pseudonymization is not the same as anonymization. The statistician can minimize requested variables and avoid exposing identities in outputs. [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng), [EDPB research guidance response](https://www.edpb.europa.eu/sites/default/files/files/file1/edpb_replyec_questionnaireresearch_final.pdf)

## Slide 11 — ISMS: protect confidentiality, integrity, availability

**Slide text**

- Confidentiality: appropriate people can access the data.
- Integrity: results and transformations remain trustworthy.
- Availability: authorized work can continue when needed.
- ISO/IEC 27001 is an ISMS reference, not clinical-performance evidence.

**Instructor notes**

Show familiar examples: controlled exports, versioned datasets and model versions, backup/recovery, and records of changes. Explain that an ISMS has a defined organizational scope. Do not teach certification, controls catalogs, or audit procedures. A certificate cannot establish that the assay or the model is clinically useful. [ISO/IEC 27001 official overview](https://www.iso.org/standard/27001)

## Slide 12 — EU AI Act: an AI medical device is "high-risk"

**Slide text**

- An AI system that is a medical device needing a notified body under the MDR or IVDR counts as high-risk under the AI Act.
- One product, two sets of rules: the device evidence, plus AI Act duties.
- Duties: risk management; data governance (training, validation, and test data relevant, representative, and checked for bias); technical documentation and logging; information for users; human oversight; accuracy, robustness, and cybersecurity.
- For devices these duties apply from 2 August 2028.

**Instructor notes**

The AI Act (Regulation (EU) 2024/1689) is horizontal: it sits on top of the MDR and IVDR rather than replacing them. Under Article 6(1), an AI system is high-risk when it is, or is a safety component of, a product covered by the listed EU product legislation (which includes the MDR and IVDR) and that product needs third-party conformity assessment. The joint MDCG 2025-6 / AIB 2025-1 FAQ (June 2025) explains the link: devices above class I (MDR) or above non-sterile class A (IVDR) map to high-risk; self-declared devices are not high-risk on this route, though other AI Act duties such as transparency can still apply. Manufacturers can meet both sets of documentation and quality-system requirements in one technical file, and a clinical investigation or performance study can also count as AI Act real-world testing. The data-governance duty is statistical work: is the training population representative of the intended population, how was missing data handled, and was performance checked by subgroup? The original date for these product-linked duties was 2 August 2027; the 2026 Digital Omnibus amendment (Regulation (EU) 2026/1744) moved it to 2 August 2028. Check the consolidated text before quoting the date outside class. [AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng), [Digital Omnibus on AI, Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj), [MDCG 2025-6 / AIB 2025-1 FAQ](https://health.ec.europa.eu/latest-updates/mdcg-2025-6-faq-interplay-between-medical-devices-regulation-vitro-diagnostic-medical-devices-2025-06-19_en)

## Slide 13 — EU Data Act: access and interpretation

**Slide text**

- Some connected-product data have user-access and sharing rules.
- Establish which product, service, user, and data are involved.
- Data-access rights do not erase privacy requirements.

**Instructor notes**

Ask whether a communicating analyzer and its portal fall within relevant provisions; do not conclude merely from the word "connected." Explain why units, timestamps, and provenance matter to someone receiving an authorized export. Do not equate all patient records or all derived scores with covered product data. The Act generally applies from 12 September 2025; a later date applies to the specified design obligation. Detailed applicability and dates are in the optional [research note](../research/eu-diagnostic-frameworks.md). [Commission explanation](https://digital-strategy.ec.europa.eu/en/factpages/data-act-explained), [Data Act](https://eur-lex.europa.eu/eli/reg/2023/2854/oj/eng)

## Slide 14 — Four frameworks: everyday examples

**Slide text**

| Framework | What it is | Usually in scope | Usually not |
|---|---|---|---|
| GDPR | EU law (2018) · personal data | Lp(a) results linked to a patient ID · coded trial data from EU sites · genetic data · wearable data of EU residents | Truly anonymized summary tables, such as a baseline TFL |
| ISMS · ISO/IEC 27001 | International standard · voluntary certification · not an EU or Japanese law | Hospital LIS and analysis server · versioned datasets and model weights · backups · vendor remote-maintenance access | Proof that a test or model works clinically |
| EU AI Act | EU law (2024) · AI systems by risk level | High-risk: AI that flags abnormal blood cells on an IVDR class B+ analyzer, or detects arrhythmia on an ECG · Transparency: a patient chatbot must say it is AI | A fixed formula with no learning, such as calculated LDL |
| EU Data Act | EU law (2023) · data from connected products | A hospital requests its connected analyzer's usage and error data from the maker · A patient shares glucose-sensor data with another app | Results typed in by staff · derived risk scores |

**Instructor notes**

GDPR, the AI Act, and the Data Act are EU regulations. An ISMS is a management system, not a law: ISO/IEC 27001 is the international standard. Students often link ISMS with Japan because Japan runs a large certification scheme (ISMS-AC); Japan's privacy law is the separate APPI. One dataset can fall under several frameworks at once: connected-analyzer data that identify a patient come under both the Data Act and GDPR, and the Data Act does not override GDPR. For contrast at the AI Act's extremes, prohibited practices such as emotion recognition in the workplace apply from February 2025, and general-purpose AI model duties from August 2025. These are teaching examples, not legal determinations; scope depends on the facts. [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng), [ISO/IEC 27001](https://www.iso.org/standard/27001), [AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng), [Data Act](https://eur-lex.europa.eu/eli/reg/2023/2854/oj/eng)

## Slide 15 — One product, five questions

**Slide text**

```mermaid
flowchart TD
    P[Fictional Lp-a test, portal, and AI risk model]
    P --> E[IVDR or MDR: evidence for the intended purpose]
    P --> D[GDPR: appropriate personal-data processing]
    P --> S[ISMS: security risks and data integrity]
    P --> I[AI Act: high-risk AI duties]
    P --> A[Data Act: applicable product-data access]
    E --> W[Statistical work: design and interpretation]
    D --> W
    S --> W
    I --> W
    A --> W
```

**Instructor notes**

This is a map of questions, not proof that every framework applies identically. Point to the collaborators: manufacturer/study team and RA for evidence strategy and classification; controller/privacy team for processing; security owners for ISMS; RA and legal for AI Act duties; relevant legal/product teams for access obligations. The statistician contributes evidence and interpretable data, not legal determinations. EMA has specific device-related roles, but is not the general EU device regulator. [EMA device overview](https://www.ema.europa.eu/en/human-regulatory-overview/medical-devices)

## Closing checks and survey

Three brief checks: (1) Is a coded test-result dataset necessarily anonymous? (2) Does an information-security certificate establish clinical performance? (3) If the AI model performs well on the developer's test set, can the team retrain it after launch without further review? Use the [answer guide](answers.md#session-3). Then allow three to four minutes for the [post-class survey](post-class-survey.md). Offer [three optional follow-up topics](presentations.md#after-session-3) without scheduling a fourth class.

## Backup slides — not presented

Kept for questions or if presentations run short; they are not part of the timed plan.

### Backup A — A proposed new use

**Slide text**

- A data scientist proposes exploring hospital test results for recruitment feasibility.
- The biostatistician asks how eligibility is defined.
- Governance/privacy and security teams check access and use.
- Data management/programming teams make the authorized data interpretable.

**Instructor notes**

Use this as an instructor-led discussion. Keep the answer high-level: new use or claim, appropriate evidence, processing purpose, security and access scope. QA examines relevant quality processes; RA helps align the claim and pathway. Do not pretend this example settles classification or legal permission. If time allows, ask the integrative question: "A study suggests a biomarker change, one lab result is missing, and a related diagnostic team proposes a research export. Which questions belong to the core roles, what collaborators are needed, and what conclusions are still unsupported?" Use the [answer guide](answers.md#final-integrative-discussion).

### Backup B — Digital data add opportunities and practical questions

**Slide text**

- Remote participation changes collection logistics.
- Wearable/sensor data bring timing, missingness, and measurement questions.
- A stream is not automatically a validated endpoint.

**Instructor notes**

A patient's home measurement can miss data for technical and behavioral reasons. Device-version changes and time alignment can affect interpretation. Do not imply a consumer wearable, an IVD assay, and medical-device software share one classification or pathway.

## References for this session

The [EU research note](../research/eu-diagnostic-frameworks.md) collects the official IVDR, GDPR, ISO, Data Act, AI Act, EMA, and MDCG references and their applicability limits. Checked 2026-10-11, with the AI and software sources added 2026-12-04. The FDA classification page (Slide 2), the Sanner/Gilero guide, the EU UDI Helpdesk classification page (Slide 3), the FDA 510(k) records and Sysmex announcements for the XN and XR analyzers (Slide 4), and the Greenlight Guru clinical-trials article (Slide 6) were checked 2026-12-04, as were the IMDRF, MDCG 2019-11, FDA PCCP, AI Act, Digital Omnibus, and MDCG 2025-6 sources (Slides 8, 9, and 12). This lesson teaches role awareness and evidence questions; it does not determine obligations for a real product.
