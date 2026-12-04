# Instructor answers and discussion guidance

Release after discussion if useful. Answers emphasize reasoning, not calculations.

## Session 1

1. **Biomarker versus events:** no. A marker response addresses the measured biological effect; additional evidence is needed for a claim about clinical events. Ask students to state the actual study question before generalizing.
2. **CRO oversight:** no. Transferring an activity does not make sponsor oversight disappear. Exact documented responsibilities depend on the arrangement.
3. **Mouse paper to first human:** no. A published animal result is a starting point, not permission. Accept any reasonable pair: a science gap (replication, whether the mouse model reflects human disease, formal safety studies, a starting dose, a human endpoint) and a business gap (funding, a company to carry it, market need, a manufactured clinical batch, regulatory and ethics permission, sites).

## Session 2

1. **Missing laboratory value:** no. Zero is a measured value, not a missing-value code. Investigate whether a valid result can be recovered, retain unresolved missingness, and apply the planned analysis approach.
2. **Association versus validated target:** people with high Lp(a) may differ in other ways (confounding), and disease could in principle affect the marker (reverse causation), so an observed association alone does not show that lowering Lp(a) would help. Variants in the *LPA* gene that raise Lp(a) are allocated at conception, so they work like a natural randomized comparison. Their association with coronary disease supports a causal role, and Mendelian randomization also estimated *how much* lowering might matter (about 100 mg/dL for a benefit comparable to 1 mmol/L LDL-C lowering). Accept answers that mention the key assumption: the variants must affect disease only through Lp(a). Genetic support raises confidence but is not proof that a drug will work; trials are still needed.
3. **eQTL versus GWAS hit:** a GWAS hit says a region of DNA is associated with the disease, but not which gene it acts through; the nearest gene is not always the one. An eQTL shows that the same variant changes how strongly a particular gene is switched on, in a particular tissue. When a disease-associated variant is also an eQTL for a gene in a relevant tissue, that gene becomes a stronger target candidate. It is still association evidence, not proof of cause.

For the role scenario: the site/lab establishes what happened; the data manager coordinates queries; CRA/operations facilitate follow-up; the programmer implements agreed rules and communicates denominators; the biostatistician assesses implications. Escalate medical, governance, QA, or RA questions when relevant, not reflexively on every record.

## Session 3

1. **Coded means anonymous:** no. If linkage or other information makes people identifiable, pseudonymized data remain personal data. Involve the controller/privacy team rather than guessing.
2. **Security means clinical performance:** no. Managing information-security risks addresses a different question from whether the test supports its intended clinical purpose.
3. **Retraining the AI model freely after launch:** no. Retraining changes a regulated device. In the US, only changes described in an authorized Predetermined Change Control Plan (PCCP) avoid a new submission; in the EU, a significant change goes back through change assessment and, where required, the notified body. Good accuracy on the developer's own test set is also not clinical validation.

## Final integrative discussion

This discussion is now a backup activity in Session 3 (Backup A), used only if time allows.

A strong answer names the clinical question and evidence level, assigns responsibilities rather than only software, and distinguishes all three contexts: real published trial, invented data example, and fictional diagnostic product.

- **Study interpretation:** the biostatistician helps assess whether the design and evidence support the conclusion. A biomarker signal is not automatically clinical benefit.
- **Missing measurement:** source investigation belongs with site/lab and data management; analysis implications belong with the statistician/programmer. Unresolved missingness cannot be hidden by creating values.
- **Research export:** the data scientist may formulate exploration or feasibility questions; governance/privacy and security collaborators assess appropriate use and access. Programming/data-management work makes the authorized export interpretable. Product/evidence questions may need RA and the diagnostic team.
- **Next development decision:** explain what is known, what remains uncertain, and what additional evidence is relevant. Do not declare a real legal obligation, device class, or drug-program outcome from the fictional scenario.

Five minutes is sufficient. Invite two or three short responses, then summarize. Do not grade students on memorizing acronyms or regulation numbers.

## Survey key

Pre-class items 3–5 and post-class items 2–4: **biostatistician; no; no**. Other survey items have no right answer. Record “unsure” separately from incorrect choices and report the response denominator.
