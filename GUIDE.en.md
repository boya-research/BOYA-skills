# Boya user guide (English)

> This guide is for researchers who have installed Boya and do not know what to ask next. For a quick view of the project, read [README.en.md](README.en.md) first; to have an agent judge which skill to use, see [ROUTER.md](ROUTER.md), which lists English trigger phrases for every skill. The Chinese guide, [GUIDE.md](GUIDE.md), is the main version and also covers the migration from 1.x and the maintainer workflow in full. Added in 2.6.0 (Draft).

## 1. Who this set of skills is for

Boya is for people doing research, in the humanities, the social sciences, and science and engineering alike: undergraduate projects, master's and doctoral theses, tidying up before a journal submission, reviewing your own manuscript, and preparing for a defense. Interviews, questionnaires, texts, and policy research, as well as controlled experiments, model evaluation, and simulation, all have matching procedures.

It fits three situations especially well:

- You know you have a thesis to write and do not know what the next step is.
- You have data, literature, or a draft, and want AI to help organize, check, and find problems.
- You want to collaborate with BOYA Desktop / Codex / Claude Code / OpenCode on research, and do not want AI to make up literature, ghostwrite conclusions, or cross the red lines of academic integrity.

Boya is not for these:

- Producing a whole paper in one click.
- Having AI decide your research question, choice of method, or where to submit.
- Dressing up citations, data, or journal rules that do not exist.
- Getting around the AI disclosure requirements of your university, journal, or advisor.

## 2. First step after installing: ask boya

If you do not know which skill to call, start from `boya`. It is the single recommended entry point: after the first call it locates you from what you have in hand, runs the next skill, and keeps a checkpoint each round. At gates such as the research question, the framework, the method, the argument, and trade-offs, it always stops and waits for your call; once you answer it continues, and you do not have to type `boya` again. The full hand-off needs the whole Boya set installed.

When locating you, `boya` also judges two things and states them in its reply so that you can correct them:

- **Type of research**: what your conclusions mainly rest on: interpreting materials, interviews, questionnaires and observation, or running experiments or code to compare results (more than one may apply). This decides whether the research design gate goes to `research-design` or `experiment-design`, and has nothing to do with whether you study the humanities or the sciences.
- **Disciplinary conventions**: for example, "social sciences: APA." These affect only venue fit, paper structure, and citation format.

It does not ask when it can tell, and asks only one question when it cannot.

The `boya_checkpoint` kept within a conversation is not written to a file by default. To continue across conversations, say explicitly "create a research file" to turn on `research-record`.

You can ask like this:

```text
I'm writing a paper on generative AI and undergraduates' learning behavior, and all I have is a vague topic. Use boya to work out which stage I'm at and which Boya skill I should use next.
```

Or:

```text
I already have a first draft and a reference list, and I want to check them myself before handing them to my advisor. Use boya to set an order of checks before submission.
```

### Language

Write in English and Boya replies in English: explanations, headings, table headers, fixed labels, and checklists. Fixed labels follow [knowledge/en/output-glossary.md](knowledge/en/output-glossary.md) (for example Must fix / Debatable / Misreading; Verified / Metadata mismatch / Not found in the sources checked / Needs manual tracing; To be supplied). Skill IDs, machine-readable keys such as `boya_checkpoint` and `supported`, and quotations from your sources stay as they are. The rule files the agent reads are written in Traditional Chinese, and the rules are the same in every language.

## 3. Choosing a skill by research stage

If you already know where you are stuck, pick the matching skill directly.

| What you want to do now | Use first |
|---|---|
| The topic is too big or too scattered, or you do not know whether it can be done | `research-question` |
| You have a topic and no reading list yet | `literature-search` |
| Check whether references really exist | `reference-check` |
| Check whether a number, a causal statement, or core evidence is supported by the source | `claim-audit` |
| Read several papers and sort out agreements and disagreements | `literature-analysis` |
| The reading is done and the theoretical lens or main framework has to be set | `theoretical-framework` |
| Research methods, an interview guide, a questionnaire, or a data design | `research-design` |
| A controlled experiment, computational experiment, model evaluation, or simulation, with the design fixed before the formal run | `experiment-design` |
| The experiment is done: organize results, record changes along the way, judge how far the conclusions can go | `experiment-analysis` |
| Build the chapters and the paragraph-level chains of argument | `paper-outline` |
| Polish paragraphs, calibrate to your own style, check whether claims are too weak or too strong | `academic-revision` |
| Simulate review and find holes before handing it in | `manuscript-review` |
| Condense the thesis into slides and practice questions before the defense | `thesis-defense-prep` |
| Write the AI use disclosure | `ai-use-disclosure` |
| Unify APA / Chicago / MLA and other citation formats | `citation-format` |
| Condense abstracts and keywords from the final manuscript | `bilingual-abstract` |
| Not sure what comes next | `boya` |
| Keep project materials, human decisions, and checkpoints to continue across conversations | `research-record` |
| Check against the target journal's author guidelines or a conference submission page | `journal-fit` |
| Draw paper figures and method diagrams from real data | `research-figure` |
| Respond to reviewers, write a rebuttal or a response letter | `review-response` |
| Implement methods, debug, and speed up training in a research codebase | `research-code` |
| Scan new papers and check whether someone has done the same topic | `paper-watch` |
| Turn a paper into a technical disclosure or first-draft patent application | `patent-draft` |
| A systematic review, PRISMA screening, or meta-analysis | `systematic-review` |
| After the paper is public or accepted, draft a thread, blog post, project page, or talk video script | `paper-promotion` |

## 4. How a complete workflow runs

The typical order is not a hard rule, but it can serve as a starting point:

```text
research-question
→ literature-search
→ reference-check
→ literature-analysis
→ theoretical-framework
→ research-design (experimental research goes to experiment-design → experiment-analysis)
→ paper-outline
→ academic-revision
→ manuscript-review
→ claim-audit
→ citation-format / bilingual-abstract
→ ai-use-disclosure
→ thesis-defense-prep
```

If you are starting from a draft that is already written, you do not need to go back to step one. Start directly from `manuscript-review`, `claim-audit`, `citation-format`, `bilingual-abstract`, or `ai-use-disclosure`.

If you are preparing a submission, it is advisable to run these first:

```text
manuscript-review
→ reference-check
→ claim-audit
→ citation-format
→ ai-use-disclosure
→ bilingual-abstract
→ journal-fit
```

The principle here: first confirm that the paper itself, its citations, and its disclosure have no hard flaws, and then check the final manuscript against the target venue. Do not do it the other way around and ask "what does this journal want," leaving AI to guess a set of submission rules.

## 5. How to use templates, knowledge cards, and evals

### templates/en/

Templates are fill-in skeletons, not model essays. Copy them into your own research project and fill them in, for example:

- `templates/en/paper-imrad.md`: the usual skeleton for quantitative or empirical papers.
- `templates/en/paper-argument.md`: a skeleton for theoretical argument.
- `templates/en/paper-policy.md`: a skeleton for policy analysis.
- `templates/en/defense-slides.md`: a skeleton for defense slides.
- `templates/en/journal-fit-checklist.md`: the submission fit checklist.
- `templates/en/preregistration.md`: a preregistration skeleton for experiments.
- `templates/en/experiment-log.md`: run cards, deviation records, independent recalculation, and corrections.
- `templates/en/work-trace-table.md`: a table that shows what AI did and what you judged.

When you use a template, fill the blanks with your real material. Where information cannot be found, keep "To be supplied"; do not ask AI to guess.

### knowledge/en/

Knowledge cards are light reference cards that remind you what to check and how to tell things apart. They are not databases.

- `knowledge/en/output-glossary.md`: the English wording of Boya's fixed labels.
- `knowledge/en/venues.md`: a method for tiering venues, and how to read the curated journal fact tables kept in `knowledge/venues.md`.
- `knowledge/en/en-academic-style.md`: common weaknesses in English academic prose and how to fix them.
- `knowledge/en/ai-experiments.md`: a checklist for evaluation, simulation, and annotation with large language models.
- `knowledge/en/deliverable-check.md`: the order, four results, and report format of the pre-delivery check, run by `claim-audit`.
- `knowledge/en/argument-discipline.md`, `cs-experiments.md`, `statistical-reporting.md`: checklists for argument, conference experiments, and statistical reporting.

### evals/

`evals/` holds regression assertions for maintainers and advanced users. Ordinary researchers do not need to read them to use Boya. Every skill has one English case (`<skill>-english-happy-path`), and there is an English routing quiz in `evals/routing/routing-quiz-en.json`.

## 6. Validation records

From 2026-12-18, Boya no longer labels skills as Draft, Beta, or Stable; changes ship as new versions. What each skill has actually been run on is recorded in [VERIFICATION.md](VERIFICATION.md) (in Chinese). English invocation (2.6.0) has been tested with an English routing quiz and one English case per skill, and has not yet been run on a full English manuscript.

For `journal-fit`, three limits matter especially:

- It does not generate journal lists, impact factors, rankings, acceptance rates, or author guidelines from memory; curated information also has to carry a source and a check date.
- The target venue's rules have to come from an original source you provide or that is actually retrieved; what cannot be found is marked "To be supplied."
- It only points out gaps. It does not decide for you whether to submit, and does not rewrite the manuscript.

## 7. Integrity red lines

Boya's bottom line is simple: AI is the copilot, not the captain.

You can ask AI to:

- Check whether citations exist.
- Organize the claims, evidence, and methods across papers.
- Turn interview questions, questionnaire items, or a chapter skeleton into a version that can be discussed.
- Simulate reviewers or committee members raising questions.
- Condense material that already exists into an abstract, a statement, or a checklist.

You should not ask AI to:

- Make up literature, data, author guidelines, or journal rules that do not exist.
- Decide your research question or choice of method for you.
- Draw conclusions for you, or write something you have no evidence for as if it were established.
- Hide the use of AI.

Anything that cannot be found, has no source, or that you are not sure of yourself should be marked "To be supplied" or "Needs human confirmation."

## 8. Examples for common situations

### All I have is a vague topic

```text
Use research-question to help me narrow "the effect of AI on undergraduates' learning" into three researchable questions. Don't decide the final question for me; only question me and point out the feasibility risks of each.
```

### I have a reference list

```text
Use reference-check to check whether these references really exist. Don't judge anything you can't find as fabricated; mark it as needing manual tracing and tell me which sources you checked.
```

### I want to know whether a citation really supports this sentence

```text
Use claim-audit to check the numbers, causal statements, comparisons, and core evidence in this manuscript first. Each one has to go back to a page, paragraph, or figure in the stated source; when there is only a DOI or an abstract, don't mark it supported.
```

### I have five papers to organize

```text
Use literature-analysis to organize these five papers into four fields: claim, evidence, method, and points open to challenge. Then make a table of agreements and disagreements.
```

### I already have a first draft

```text
Use manuscript-review to play a methods reviewer, a field reviewer, a devil's advocate, and an editor, and find the problems this draft most needs to fix. Grade them as Must fix, Debatable, or Misreading.
```

### I'm running an experiment and want to settle the design first

```text
I want to show: <one sentence>. I have <data / models / instruments>. Use experiment-design to write the conclusion table and the design card, run a trial to measure cost first, and then draft the preregistration. I decide the hypotheses, the primary metric, the thresholds, and the budget.
```

### The experiment is done and the results need organizing

```text
The preregistration is locked and the formal experiment is done; along the way I changed <what>. Use experiment-analysis to judge each hypothesis against the preregistration, write the change into a deviation record, label every conclusion confirmatory / controlled but not preregistered / exploratory / descriptive, and don't drop any group.
```

### I want to keep my progress across conversations

```text
Use research-record to create a file for this research project. Keep only material pointers, decisions I have confirmed, unknowns, and the latest boya_checkpoint; don't copy the full text of the paper.
```

### I want a check before submission

```text
I have the final manuscript and the target journal's author guidelines. Use journal-fit to check the fit, listing only must-fix, should-fix, and items to be verified. Don't revise the manuscript for me, and don't add any journal rule I haven't provided.
```

## 9. For maintainers

To change or add a skill, read [AGENTS.md](AGENTS.md), [CONVENTIONS.md](CONVENTIONS.md) (§12 covers English invocation), [RULES.md](RULES.md), [VERIFICATION.md](VERIFICATION.md), and [evals/README.md](evals/README.md) first. These are in Chinese. When a Chinese template or knowledge card changes, its English version under `templates/en/` or `knowledge/en/` changes in the same commit, and new fixed labels are added to the output glossary.
