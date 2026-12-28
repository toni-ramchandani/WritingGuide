# Towards Data Science: article development and submission guide

Version 1.0 • Policy checked 28 December 2026 • Maintained in WritingGuide

This is an independent editorial workflow for preparing original work for Towards Data Science (TDS). It is not an official TDS document, an endorsement, or a promise of acceptance. It turns publication requirements into decisions a writer and reviewer can inspect.

Use it as the publication-specific layer alongside the [Zain narrative guide](../Zain_Style_Writing_Pack/ZAIN_STYLE_GUIDE.md) and [technical review kit](../Technical_Article_Editorial_Kit_v1_0/06_EDITORIAL_REVIEW.md). If the brief explicitly selects [Zen](../Zen_Style_Writing_Pack/ZEN_STYLE_GUIDE.md), preserve that choice. A publication-specific requirement takes precedence over house preferences about presentation; neither overrides factual accuracy, authorship, permissions or the author's instructions.

## 1. Sources, authority and maintenance

| ID | Official source | Use |
| --- | --- | --- |
| T1 | [Submission landing page](https://towardsdatascience.com/submissions/) | Current positioning and submission entry point |
| T2 | [Submission guidelines](https://towardsdatascience.com/submission-guidelines/) | Editorial requirements |
| T3 | [Writer FAQ](https://towardsdatascience.com/writers-faq-462571b65b35/) | Rejection, AI assistance and practical clarifications |
| T4 | [Image and data guidelines](https://towardsdatascience.com/image-data-guidelines/) | Permissions and attribution |
| T5 | [Comprehensive guidelines supplied in the original review](https://towardsdatascience.com/questions-96667b06af5/) | Additional context, including longform and submission instructions |

Read the live pages before each submission. Record the check date and meaningful changes. The current landing page points to write.insightmediagroup.io; the older comprehensive page points to contributor.insightmediagroup.io. Follow the live landing page rather than assuming the older link or a Medium publication workflow is still the correct entry.

If official pages disagree, record the discrepancy and consult the relevant current page or editor. Do not silently invent a reconciled policy. These pages were read directly in the browser for this version; search extraction was incomplete.

This guide uses two labels:

- **TDS requirement or stated preference:** backed by a source above.
- **House review practice:** a proposed method for meeting the editorial objective, not an official TDS rule.

## 2. Establish the exact manuscript

Before reviewing an existing submission, record its title, complete text, revision date, shared URL and assets. Preserve the rejection wording and date if available. A conversation title or similarly named file is not enough to establish identity.

If the submitted revision cannot be recovered, review the located draft conditionally. Report “confirmed in the saved draft,” “possible risk in the submitted version,” and “unknown” separately. Never claim to know an editor's unreported reasoning.

For new articles, freeze a review copy before the final check. Record subsequent material edits. A review of last week's draft does not approve today's revised claims or figures.

## 3. Decide whether the article deserves this publication slot

TDS emphasizes original, specific, useful work for data and AI practitioners. Its landing page favors a concrete problem and a timely reason to read. [T1] Its guidelines ask for a distinct contribution, a clear message and supporting reasoning. [T2]

**House practice: write this brief before drafting.**

| Field | Required answer |
| --- | --- |
| Reader | A specific reader with relevant prior knowledge |
| Problem | One question, failure or decision |
| Contribution | What this article adds beyond available explanations |
| Evidence | What will establish that contribution |
| Outcome | What the reader can explain, diagnose, build or decide |
| Boundary | Claims and adjacent topics the piece will not attempt |
| Relevance now | A real change, recurring unresolved problem or recent lesson |
| Article type | Explainer, investigation, tutorial, comparison or experience-based analysis |

“AI inference is important” is a topic, not a contribution. “Use a worked request to distinguish queueing, generation and tool delay before choosing an optimization” is a testable editorial promise. The latter still needs an archive check.

### Archive comparison

Read a small, relevant set of existing TDS articles, starting with the closest matches. Three is a useful house default, not a quota or TDS rule. Compare the actual explanations, not just headlines.

| Existing article and date | What it already teaches | What remains unresolved | Evidence our article adds |
| --- | --- | --- | --- |
| | | | |

Do not claim an angle is unique because a search returned nothing. Distinguish an incomplete search from a gap. A valid addition might be a clearer derivation, a neglected counterexample, a new implementation change, or a carefully justified comparison. Merely combining more familiar topics is weak differentiation.

Published articles demonstrate editorial choices, not technical infallibility. Verify their consequential claims against primary sources before reusing them.

**Stop condition:** if the only distinction is “longer,” “more comprehensive,” “new wording,” or “more sources,” revise the brief before producing prose.

## 4. Match evidence to the article's promise

**House practice: select the evidence mode explicitly.**

| Article type | Sufficient evidence can include | What would break the promise |
| --- | --- | --- |
| Mechanism explainer | Original synthesis, primary references, a complete illustrative trace, calculation or counterexample | Definitions with no worked consequence |
| Technical investigation | Recorded observations, alternatives, a discriminating check and bounded conclusion | Declaring a root cause from a symptom alone |
| Tutorial | Runnable steps, pinned dependencies where material, expected behavior and a useful failure case | Essential missing setup or invented execution |
| Comparison | Comparable workloads, measurement boundaries, baselines and limitations | Treating unrelated vendor benchmarks as a fair contest |
| Experience-based article | Real decisions and observations the author can substantiate | Fiction presented as lived experience |

Code and a new benchmark are not universal admission requirements. TDS describes several ways to establish an argument, including examples and synthesis. [T2] Add code when it fulfills the reader promise; do not manufacture a lab to make an explainer look practical.

Maintain a claim ledger:

| Claim | Source or artifact | Evidence type | Conditions and limits | Reader-facing location |
| --- | --- | --- | --- | --- |
| | | observed / reported / documented / calculated / illustrative / inferred | | |

Recompute arithmetic and units. Check dates, versions and metric definitions. A linked paper supports only what it actually studies. A vendor result remains attributed to the vendor unless independently reproduced.

## 5. Preserve the author's contribution when using AI

The FAQ permits judicious AI assistance while expecting the author's own ideas, expertise, perspective and voice. It also acknowledges unreliable detection tools. [T3]

**House practice:** begin with the author's actual question, observations, interpretations and choices. Use assistance for source discovery, outlining, criticism, consistency checks and editing. The author must understand and own the resulting argument. Follow any disclosure questions in the current submission form truthfully.

Do not:

- invent a deployment, experiment, colleague, customer, quote or personal memory;
- add “I learned” to turn a synthetic example into claimed experience;
- rewrite merely to evade an AI detector;
- treat a list of forbidden phrases as evidence of originality;
- mistake fluent synthesis for a distinctive contribution.

Ask the author for missing experiential details when the piece depends on them. An honest source-led explainer is preferable to fabricated firsthand authority.

## 6. Build one argument across the article

**House practice:** give every section a job in the same reasoning chain. For each section, write the reader question it answers and why the next section becomes necessary.

A useful structure is:

1. Establish a concrete question and the intended result.
2. Give the minimum background needed to understand it.
3. Trace a representative case through the mechanism.
4. Introduce a competing explanation, failure or boundary.
5. Use evidence to resolve the choice.
6. End with a conclusion the reader can apply.

These are reasoning tasks, not mandatory headings. An explainer may use a different sequence if the reader can still follow the argument.

A running example should connect the important sections. Do not introduce a refund assistant, abandon it for unrelated memory arithmetic, introduce a different scheduler workload, and conclude with an unrelated deployment checklist unless those transitions serve a deliberate comparison.

### Scope audit

Label every paragraph: mechanism, evidence, example, qualification, decision or transition. Remove repeated work. Move unrelated material to research notes. Keep depth that the central argument needs.

TDS supports longform; its comprehensive guidance discourages splitting articles below roughly 25 minutes solely into multiple posts. [T5] Do not convert this into a hard length limit. Choose length from the promised reasoning and the actual reading experience.

### Voice audit

Look for repeated contrast formulas, generic warnings, staged suspense, paragraph-per-sentence formatting, and recurring summary slogans. Assess them in context. A necessary distinction is useful; repeating the same cadence through fifteen sections can flatten the author's voice.

Replace vague emphasis with a consequence for the case. Preserve uncertainty, units, conditions and technical terms during every style edit. Do not sacrifice correctness for a punchier sentence.

## 7. Treat figures as technical claims

**House practice:** each diagram must answer a question the prose cannot communicate as efficiently. Review:

- actors and boundaries;
- arrow meanings;
- temporal order;
- state ownership and updates;
- conditions omitted from a simplified picture;
- caption, provenance and readable labels.

A figure that describes generation must distinguish the token currently processed from the next token selected. A component stack is not automatically a control-plane/data-plane diagram. A curve is not a benchmark unless its plotted data was measured.

TDS asks for usable code and equation presentation, citations and a non-promotional conclusion. Its reference format includes numbered entries with author, title, year and source. [T2] Use copyable code rather than screenshots. Test equations in the publisher's actual preview; raw Markdown or LaTeX that works locally may not render there.

## 8. Rights and attribution are checked separately from visual quality

TDS requires commercial-use rights or permission for relevant images and datasets, plus attribution. Public availability is insufficient. AI-generated images also need permitted use; the image rules restrict imitating protected works and using real people's names or likenesses. Purchased-image terms and evidence matter. [T4]

**House practice: keep an asset ledger.**

| Asset | Creator/source | Permission or license | Required credit | Checked date | File used |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

Credit original diagrams visibly and accurately. If a figure is adapted, distinguish source ownership from the adaptation. Do not treat alt text as the visible attribution. Keep required permission evidence with the private handoff.

For a dataset, record its original owner and terms independently from any software license. For synthetic data, state that it is synthetic and how it was constructed. For sensitive material, confirm the author can disclose it.

The FAQ also cautions against visual clickbait, text-heavy title overlays and logos in featured images. [T3] Select a useful original graphic or a properly sourced image that complements the article. A full-height architecture diagram may work in the body while cropping badly in a preview.

## 9. Final review of the actual submission

Run distinct passes; do not let a high overall score erase a major issue.

| Pass | Question | Required evidence |
| --- | --- | --- |
| Contribution | Why publish this piece alongside existing coverage? | Completed comparison and explicit addition |
| Technical | Do the mechanisms, numbers and conclusions hold? | Claim ledger and scoped verification |
| Narrative | Does the opening's question develop and get answered? | Complete-manuscript read |
| Authorship | Does this reflect the author's knowledge and choices? | Author review; truthful provenance |
| Visual and rights | Are diagrams accurate, readable and permitted? | Asset inspection and ledger |
| Submission | Does the shared version work for an editor? | Preview, links, profile and form checks |

TDS's FAQ lists poor formatting, insufficient originality, promotional content and other problems among rejection factors; it says decisions commonly involve a combination. [T3] Prioritize major structural issues before caption polish.

Use this finding format:

| ID | Severity | Exact passage or asset | Problem | Replacement or concrete action | Supporting source | Status |
| --- | --- | --- | --- | --- | --- | --- |
| | blocker / major / minor | | | | | |

**Verdict:** BLOCK, REVISE, or READY TO SUBMIT. “Ready” means the recorded checks passed, not that TDS will accept it. Mark inaccessible material UNVERIFIED; never silently pass it.

Record reviewer identity honestly. A second pass by the same assistant is not an independent human review. An outside reader can reveal unclear assumptions that repeated self-review misses.

## 10. Submission procedure

Start at [TDS's current submission page](https://towardsdatascience.com/submissions/), then follow its live form. Include the short coverage/relevance note requested there. [T1] Drafting on Medium is not, by itself, an established rejection reason.

Before sending:

- Open the exact shared draft with the access the editor will have.
- Check title, subtitle, heading hierarchy and complete body.
- Verify every essential image loads and has its credit.
- Read equations at ordinary desktop and phone widths.
- Test critical links; remove editorial notes and unused placeholders.
- Confirm the author profile and any requested declarations.
- Preserve a dated copy of what was submitted.

**House submission-note template:**

> This article addresses [specific reader problem]. It adds [distinct contribution] through [actual evidence or explanatory method]. It is relevant now because [supported reason]. Readers will leave able to [bounded outcome].

Fill only with true claims. Do not promise an unheard-of discovery or independently measured results you do not have. Acceptance into an author payment program is separate from editorial acceptance.

If rejected, retain the exact response and re-evaluate contribution and scope before changing wording. Consult current resubmission instructions. Do not send duplicate copies through multiple routes without a reason.

## 11. Reusable review request

> Read the current TDS sources linked in this guide and the exact manuscript and assets. First establish manuscript identity and evidence mode. Compare relevant existing coverage. Separate official rules, house preferences, observed defects and uncertain rejection hypotheses. Review contribution, scope, technical claims, narrative, authorship, figures, permissions and publisher rendering. Supply exact passages and corrective actions. Preserve valid qualifications. Do not require code for every explainer, invent personal experience, infer AI authorship from style, or assign an acceptance probability. Finish with a justified submission verdict and explicit unverified items.

## 12. Change log

- **1.0 — 28 December 2026:** Initial TDS-specific workflow. Adds version identity, contribution comparison, explicit AI-assistance boundaries, publisher-preview checks and evidence-based verdicts to the existing narrative and technical guides. This guide is original editorial synthesis; official requirements remain controlled by the linked TDS pages.
