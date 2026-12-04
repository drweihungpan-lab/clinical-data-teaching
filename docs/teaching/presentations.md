# Open topics and short presentations

After session 1, **every student** completes one take-home exercise, and the instructor picks two students to present it at the start of session 2. After session 2, **every student** also completes a second take-home exercise on AI in drug development and presents it over coffee at the instructor's office hour (or at another booked appointment). Session 3 opens with **five** of these AI presentations: the instructor picks five students at random on the day, and each has up to 10 minutes including questions. The three session-2 topics below are now optional reading, not session-3 presentations. All presentations are ungraded, with brief constructive feedback. The final session's topics are optional follow-up reflections; no fourth meeting is assumed.

## Preparation and selection

For the session-3 AI presentations, every student comes prepared; the instructor picks five at random at the start of the session. No confidential information, coding, or detailed legal analysis is needed.

Use at most five slides: question/context; one explanation or example; evidence/source; limitations; takeaway. Cite one or two primary sources. A good presentation states what the evidence shows, what it cannot show, and which professional role contributes. If class sessions leave no research interval, use the supplied source and prepare a short interpretation rather than a fresh literature search.

The instructor gives one strength and one correction or next question. Feedback focuses on clarity, source accuracy, role awareness, and calibrated conclusions rather than visual polish or speed. Keep feedback within the schedule's transitions.

## After session 1: take-home exercise — why did these trials stop?

**Everyone does this exercise.** At the start of session 2 the instructor picks **two students** to present, so everyone should arrive ready. Presenters use **no more than five slides** and about eight minutes. Everyone else should be ready to share one finding in the short class discussion that follows. No coding is needed; a spreadsheet or a hand-made table is fine.

**The question.** Session 1 split failure reasons into the drug and the science versus operations. When real trials stop early, which kind of reason do sponsors give, and what can a public registry tell you, or not tell you?

**Steps**

1. Go to [ClinicalTrials.gov](https://clinicaltrials.gov/) and choose one condition (for example Alzheimer's disease, heart failure, or a cancer type you are interested in).
2. Filter to interventional studies, phase 2 or phase 3, with overall status **Terminated**. Write down the date and the exact filters so someone else could repeat your search.
3. Look at about 20 trials. In each record, find the **"Why Stopped"** reason. You can also download the results with that column included.
4. Sort each reason into one of three groups: **science** (lack of efficacy or futility, safety), **operations** (recruitment, funding or business decision, design, sites, supply), or **unclear / not stated**.
5. Count each group. Compare your result with the published finding that insufficient accrual was the leading non-data reason among terminated trials ([Williams et al., 2015](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0127242)).

**Five slides at most**

1. Your question and search: condition, filters, search date, number of trials found and how you chose 20.
2. Your counts: science, operations, unclear. A simple table is enough.
3. One trial in detail: its NCT number, what it tested, and why it stopped, in your own words.
4. Limitations: what the "Why Stopped" field cannot tell you.
5. Takeaway: what you learned, and which role (statistician, data manager, clinical operations, sponsor) might have prevented or caught the problem.

**What a good answer notices.** Many reasons are vague ("sponsor decision," "business reasons"), point elsewhere ("see detailed description"), or are blank. That is real missing and messy data. The field covers trials that **stopped early**; a trial that ran to the end and missed its primary endpoint shows "Completed" and has no "Why Stopped" reason, so this sample cannot estimate why *drugs* fail. A program-level decision (for example, stopping development after another trial's results) can appear as the reason for many trials at once. Different search filters and dates give different samples.

**Instructor notes.** Choose presenters with different conditions if possible, so the class can compare. Spend the remaining minutes asking: did operations reasons outnumber science reasons? What share was unclear? What denominator did each presenter use? A search on 2026-11-25 for terminated phase 3 Alzheimer's disease trials returned 70 records, with reasons ranging from an unfavorable risk–benefit result, to an investigator leaving the site, to "see termination reason in detailed description," to blank. Counts change as the registry updates.

## After session 2: take-home exercise — where can AI improve drug development?

**Everyone does this exercise.** Read the review by [Zhang et al., "Artificial intelligence in drug development," *Nature Medicine* 31, 45–59 (2025)](https://doi.org/10.1038/s41591-024-03434-4). It surveys AI across the whole pipeline: identifying disease targets, drug discovery, preclinical and clinical studies, and post-market surveillance, and ends with current challenges. If the journal page asks you to sign in, use the university library access or ask the instructor for a copy.

**The task.** Choose **one** part of the pipeline you think AI can improve, and make a **five-slide** presentation arguing your case. You may pick an application the article describes or propose your own, but tie it to the article. No coding is needed.

**Five slides**

1. The problem: which stage you chose, and what is slow, costly, or error-prone there today.
2. The AI idea: what the AI would do, and what would change if it works.
3. The data: what data it needs, where the data come from, and whether they are good enough (missing, biased, or messy?).
4. Limits and risks: what could go wrong, and what still needs an experiment, a trial, or a human check.
5. Takeaway: which role (bioinformatician, statistician, data manager, clinical operations, regulator) would check or use the output.

**When and where you present.** Present at the instructor's office hour on **Wednesday 2 December 2026, 10:00–12:00**: we will get coffee and you give your short presentation. If you cannot come then, contact the instructor to make another appointment.

**What a good answer notices.** It names a specific step, not "AI for drug discovery" in general. It says what data the model learns from and how that data could mislead, connecting to Session 2's points on genetic evidence, missing data, and RWD. It separates a prediction from evidence: a predicted structure, binder, or patient subgroup still needs confirmation. It names who is accountable for the decision.

## After session 2: topics for session 3

These were offered as session-3 presentation topics. Session 3 now opens with five AI presentations instead, so the topics remain as optional reading and discussion.

| Topic | Question to answer | Suggested starting point |
| --- | --- | --- |
| Missing laboratory result | Who investigates the observation, who assesses its analysis impact, and how is missingness communicated? | [Role demonstration](roles.md#a-missing-laboratory-result-instructor-demonstration) and [synthetic-data guide](../../data/synthetic/README.md) |
| Genes as evidence | How did human genetics (GWAS and Mendelian randomization) support Lp(a) as a drug target, and what is one way genetic evidence can still mislead (pleiotropy, the wrong gene, a different tissue)? | [Session 2](session-2.md#slide-11--validating-a-real-target-lpa) and [Burgess et al., 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6481553/) |
| RWD feasibility | What separates a potentially eligible patient count from a feasible recruitment estimate? | [Session 2](session-2.md#slide-30--rwd-informs-trial-feasibility); use a hypothetical example |

## After session 3

These are optional reading/reflection topics, not an additional presentation assignment.

| Topic | Question to consider | Starting point |
| --- | --- | --- |
| Diagnostic claim | How would an assay measurement claim differ from an individualized risk-prediction claim? | [Diagnostic case](case-study.md#separate-fictional-diagnostic-product) |
| Data reuse | Why is a useful, coded dataset not automatically permitted for a new study? | [EU framework note](../research/eu-diagnostic-frameworks.md) |
| Careers and collaboration | Which of the four core roles suits your interests, and what would you need to learn next? | [Role comparison](roles.md) |
