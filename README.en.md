Languages: [繁體中文](README.md) | [简体中文](README.zh-CN.md) | [English](README.en.md) | [日本語](README.ja.md)

> **Public boundary**: this repository is the only public source of the official BOYA Skills. Desktop, Website, Web, API, and product assets stay in the private [BOYA Product](https://github.com/DylanChiang-Dev/BOYA-product) monorepo. The Skills can be downloaded and installed without a BOYA account.

<div align="center">

# Boya 博雅

### An AI workflow for papers and experiments, across the humanities, social sciences, and STEM

**You don't need to write code. With BOYA Desktop / Codex / Claude Code / OpenCode, you can take a paper from "vague topic" to "ready to hand in," one step at a time.**

<strong>AI does the grunt work; you make the judgments.</strong><br/>
Boya helps you sharpen a topic, check citations, read literature, design methods and experiments, interpret results, build an outline, revise drafts, review your own manuscript, and prepare for a defense or a submission;<br/>
it does not make up literature, ghostwrite conclusions, pick the good-looking results, or help you hide AI use.

*From 2.6.0, every skill can be invoked in English and replies in English. See [Using Boya in English](#-using-boya-in-english) and [GUIDE.en.md](GUIDE.en.md).*

<br/>

[![Stars](https://img.shields.io/github/stars/DylanChiang-Dev/BOYA-skills?style=for-the-badge&logo=github&color=ffca28)](https://github.com/DylanChiang-Dev/BOYA-skills/stargazers)
[![Forks](https://img.shields.io/github/forks/DylanChiang-Dev/BOYA-skills?style=for-the-badge&logo=github&color=42a5f5)](https://github.com/DylanChiang-Dev/BOYA-skills/network/members)
[![License: MIT](https://img.shields.io/badge/License-MIT-4caf50?style=for-the-badge)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-26-7e57c2?style=for-the-badge)](#-the-26-skills)
[![version](https://img.shields.io/badge/version-2.9.1-7e57c2?style=for-the-badge)](MEMORY.md)
[![English](https://img.shields.io/badge/English-Supported-e4002b?style=for-the-badge)](#-using-boya-in-english)

</div>

---

If you are writing a thesis or a paper, Boya is not trying to turn you into an engineer. It takes the steps that advisors, methods courses, and pre-submission checklists "never explain all in one place" and breaks them into processes an agent can walk through with you.

You can start here:

- **Topic too big**: narrow a vague idea into a researchable question.
- **Literature a mess**: check whether citations are real, and build a literature matrix and review threads.
- **Running an experiment**: first fix in writing how the result will be judged and lock a preregistration, then run it formally; afterward, judge the results honestly by the rules set in advance, and write up what did not pass as well.
- **Draft due**: review it yourself, format the citations, write the AI use disclosure, and then prepare for the defense or the submission.

The main README is in Traditional Chinese: [README.md](README.md). 简体中文见 [README.zh-CN.md](README.zh-CN.md)。日本語は [README.ja.md](README.ja.md)。

The English user guide is [GUIDE.en.md](GUIDE.en.md): where to start after installation, which skill to use at each research stage, and how templates, knowledge cards, and evals fit together.

What this repository does, in one sentence: **it takes the kind of judgment an advisor carries in their head, "three papers in and I know whether this topic can work," breaks as much of it as possible into explicit rules and questions, and writes them up as procedures you can call on at any time.** It narrows the information gap. It does not do the research for you.

## 🧭 Core belief

> ### AI is the copilot, not the captain.

Boya's highest design principle is **human-in-the-loop**: the workflow can hand off from step to step automatically, but at every gate that "only you can decide," it makes a **hard stop and waits for your call**. That is also the one line that separates it from a "fully automatic paper machine." The points below all unfold from this principle.

- **Outsource the grunt work, keep the judgment.** Skills handle searching, checking, formatting, and simulated questioning. The research question, the choice of method, and the interpretation are always yours.
- **Every citation goes back to its source.** `reference-check` only shows that a work exists and that the reference matches; weight-bearing claims are then checked against the located original with `claim-audit`, and whether to fix anything is still your decision. Outside evidence: in a controlled experiment in a 2026 Nature paper, when the literature search module was replaced with a direct call to a general model (o4-mini), an average of 44.5% of the references in 15 experiment proposals were fabricated (Ghareeb et al., [doi:10.1038/s41586-026-10652-y](https://doi.org/10.1038/s41586-026-10652-y); the authors' own evaluation, a result for one specific model).
- **Transparency, not concealment.** Every skill encourages keeping a trail and disclosing AI use. The goal is quality, not hiding the fact of collaboration.
- **Routes follow the type of research, not a humanities or science label.** At the start, `boya` judges what your conclusions rest on (interpreting materials / interviews and questionnaires / experiments or computation), and does not ask when it can tell; discipline only decides conventions of journals, structure, and citation format.
- **Human-in-the-loop, not one click to the end.** This is not a fully automatic paper machine. The workflow calls up the next step by itself, and stops at every gate that only you can decide; at each step AI does the work and you hold the controls.

## 🗺️ Workflow map

From an idea to a paper that can be submitted, twenty-six skills each cover one stretch, with `boya` navigating on top. The research design gate does not split by humanities and science. It looks at what the conclusions rest on: interpreting materials or interviews and questionnaires go to research design; running experiments or code to compare results goes to experiment design and analysis; a study with both takes both routes, and they meet again at the outline:

```mermaid
flowchart TD
    Start([💡 An idea]) --> S1[Sharpen the topic<br/>research-question]
    S1 --> S2[Find literature<br/>literature-search→reference-check]
    S2 --> S3[Read literature<br/>literature-analysis]
    S3 --> SF[Theoretical framework<br/>theoretical-framework]
    SF --> S4[Research design<br/>research-design]
    S3 -.experimental research.-> SE[Experiment design and preregistration<br/>experiment-design]
    SE --> SR[Run records and interpretation<br/>experiment-analysis]
    S4 --> S5[Build the skeleton<br/>paper-outline]
    SR --> S5
    S5 --> S6[Write the draft<br/>academic-revision]
    S6 --> S7[Review it yourself<br/>manuscript-review]
    S7 --> SC[Weight-bearing claims back to source<br/>claim-audit]
    SC --> S8[Final version and defense<br/>thesis-defense-prep · citation-format · bilingual-abstract]
    S8 --> S9[Fit to the venue<br/>journal-fit]
    S9 --> S10[Ethics and disclosure<br/>ai-use-disclosure]
    S10 -.reviews arrive.-> SRR[Responding to reviewers<br/>review-response]
    SR -.figures needed.-> SFG[Research figures<br/>research-figure]
    S10 --> End([📄 A paper ready to submit])
    RM{{boya<br/>the spine that navigates throughout}} -.locates where you are.-> S1
    RM -.which skill to call.-> S5
    RM -.what only you can decide.-> S10
    RR{{research-record<br/>optional project file}} -.syncs checkpoints once turned on.-> RM
```

## 📦 The 26 skills

> **One entry point plus twenty-five dedicated skills makes twenty-six.** You only need to call `boya` first and it hands off automatically; experienced users can still call any dedicated skill directly. The real-case evidence from 1.0 is kept. 2.0 added claim auditing, the optional research file, approved local revision, and one-question-at-a-time onboarding; what each skill has actually been run on is recorded as it is in [`VERIFICATION.md`](VERIFICATION.md).

### Core · one per stage

| skill | What it does | Stage |
|---|---|---|
| [`research-question`](skills/research-question) | Socratic sharpening of a topic: your puzzle → bounded divergence → convergence by three questions (new / feasible / who cares) → simulated advisor → a one-page research question brief; it questions and does not hand you answers | Topic |
| [`literature-search`](skills/literature-search) | Literature prospecting: breaks the research question into a search strategy and uses OpenAlex / Crossref / Semantic Scholar to retrieve a **list of candidates still to be verified**, tiered by relevance; optional "what to read first" venue hints checked against official lists with edition years; hands off to checking and close reading; never fabricates | Finding literature |
| [`reference-check`](skills/reference-check) | Reference checking: verifies existence and bibliographic fields through public APIs, catching mispasted DOIs, wrongly split names, and entries not found in the sources checked; not found is never judged fabricated | Finding literature |
| [`literature-analysis`](skills/literature-analysis) | Close reading and matrix: four-field notes per paper (claim / evidence / method / points open to challenge), a cross-paper comparison matrix, and a map of the conversation for the review | Reading literature |
| [`theoretical-framework`](skills/theoretical-framework) | Anchoring the theoretical framework: lays out candidate frameworks from the literature map (what each explains / theoretical cost / support on hand), recommends a layering (main framework → mediating mechanism → empirical handle → landing point), with a hard GATE where you choose the main framework | Framework |
| [`research-design`](skills/research-design) | Research design: a map of methods, drafting interview guides and questionnaires with human calibration, role-played trial interviews, coding suggestions (interpretation stays with you), and checks for statistical fallacies | Design |
| [`experiment-design`](skills/experiment-design) | Experiment design and preregistration: lays out the one sentence to be shown as "what we say if the result leans each way," checks that the comparison is like for like, fixes other conditions, pairs baselines with an upper reference, separates tuning from testing, pairs automatic scoring with human comparison, and runs a trial to measure cost before locking | Experiment design |
| [`experiment-analysis`](skills/experiment-analysis) | Run records and interpretation: one run card per formal run, deviation records for changes after locking, hypothesis verdicts against the preregistration, and every conclusion labeled confirmatory / controlled but not preregistered / exploratory / descriptive; unfavorable results are reported as they are | Experiment analysis |
| [`paper-outline`](skills/paper-outline) | Paper skeleton: chooses a structure (IMRaD / review / theoretical argument / policy), grows the outline, and builds paragraph-level claim–evidence–warrant chains; can draft one section at a time from the author's material, with every sentence tied to material and gaps marked | Outline |
| [`academic-revision`](skills/academic-revision) | Academic revision: calibrates to the author's voice from older writing, revises existing paragraphs, and diagnoses stock phrasing and hollow structure; optional sidecar hashes and an approval list guarantee "only these paragraphs change"; claim-strength calibration in both directions | Draft |
| [`manuscript-review`](skills/manuscript-review) | Pre-submission review (**simulated review**): a panel of reviewers (methods / field / devil's advocate / editor) in turn, an integrity self-check, and graded comments (Must fix / Debatable / Misreading) | Review |
| [`claim-audit`](skills/claim-audit) | Claim-to-source audit: goes back to the source first for numbers, causation, comparisons, trends, and core evidence; locates the original, records a verdict and pass / review / block, and does not take the existence of a DOI for support of the content | Claim audit |
| [`thesis-defense-prep`](skills/thesis-defense-prep) | Defense preparation: thesis → slide skeleton, layered hard questions (clarification / method / theory / contribution / traps), and answering strategies | Defense |
| [`journal-fit`](skills/journal-fit) | Fit to the venue: checks the final manuscript against the target journal's real author guidelines or a conference's current submission page (including the conference branch), listing must-fix / should-fix / to be verified; does not invent venue rules or CCF tiers and does not choose the venue for you | Submission |
| [`research-figure`](skills/research-figure) | Research figures: draws paper figures from real data with rerunnable code, plans the three core kinds of figure (motivating example, method overview, main results), and checks overlap, alignment, and font size before delivery; method diagrams may be generated with an image model and checked item by item by the author, and data figures are never drawn by an image model | Figures |
| [`review-response`](skills/review-response) | Responding to reviewers: a fixed number for every comment, mapped to a response strategy and a manuscript location; writes a conference rebuttal or a journal response letter and audits at the end for anything missed; no invented results, and only changes the author agrees to and can make are promised | Reviewer response |
| [`research-code`](skills/research-code) | Research code and training: reads the existing project first and reuses baselines, maps each module of the method onto code, debugs by reproduce / root cause / smallest fix / verify, measures bottlenecks before optimizing; does not change evaluation or data splits, and says so when something has not been run | Research code |
| [`paper-watch`](skills/paper-watch) | Tracking new papers: scans new papers against your research profile when called, de-duplicates, tiers by relevance, and flags possible overlap; no automatic scheduling, and candidates come only from real queries | New papers |
| [`patent-draft`](skills/patent-draft) | Paper to patent first draft: reminds you about the timing of disclosure first, then turns the paper into a technical disclosure and first drafts of claims and description for a China invention patent; uses the author's material only, gives no legal advice, and goes to a patent agent for review | Patent |
| [`systematic-review`](skills/systematic-review) | Systematic review: locks the protocol first under PRISMA 2020, two independent screeners plus the researcher's ruling, fixed exclusion codes, seed studies to check for misses, and flow-diagram numbers calculated from the record files | Systematic review |
| [`paper-promotion`](skills/paper-promotion) | Promotion after publication: once the paper is public or accepted, drafts a social media thread, a blog or newsletter post, a project page, a talk video script, a code release README, or a policy brief; checks the timing of disclosure first, ties every sentence to the paper and never claims more than the paper; no invented links or praise, and never posts for the author | Promotion |
| [`ai-use-disclosure`](skills/ai-use-disclosure) | AI use disclosure: inventory of use → plagiarism / ghostwriting / assistance → an honest, specific statement in the target institution's format → a trail as your own evidence | Disclosure |

### Finishing · the final version

| skill | What it does | Stage |
|---|---|---|
| [`citation-format`](skills/citation-format) | Citation formatting: converts to and unifies APA / Chicago / MLA, matches in-text citations with the reference list one to one (catching orphans), and marks missing fields without making them up; **format only, no check of authenticity** | Format |
| [`bilingual-abstract`](skills/bilingual-abstract) | Abstracts in Chinese and English: condenses the final manuscript into a Chinese abstract and an English abstract (rewritten by English conventions, not translated word for word) with keywords in both; condenses only, adds nothing, and checks every number | Abstract |

### Navigation · the spine

| skill | What it does | Stage |
|---|---|---|
| [`boya`](skills/boya) | **The single recommended entry point**: after the first call it locates you, runs the next skill, and keeps checkpoints; for the research question, framework, method, and trade-offs it always makes a hard stop and waits for your call | Navigation |
| [`research-record`](skills/research-record) | Research project file: once you explicitly turn it on, it keeps material pointers, human decisions, unknowns, and boya checkpoints; it does not copy full text and never confirms decisions for you | Optional throughout |

## 🚀 Installation

> Boya 2.0 replaced 14 technical IDs. When upgrading from 1.x, do not simply copy over the old installation, or old directories will sit beside the new skills and trigger twice. Follow the [2.0 migration table in GUIDE.md](GUIDE.md#boya-20-名稱遷移) to confirm and remove the old copies first. New users install the whole set and simply start from `boya`.

### Option 1: BOYA Desktop (recommended)

[BOYA Desktop](https://boya-website.pages.dev/zh-hant/desktop/) is a local-first, first-party research workbench that puts the Boya workflow, documents, notebooks, run records, and the chain of evidence in one interface. After installing, open your research folder and start from `boya`; there is no need to copy skills separately.

What is public at present is a macOS Apple Silicon Preview. For Windows, Intel Macs, or users who prefer an existing agent, use the manual options below.

### Option 2: ask an agent to install the whole set

Open Codex, Claude Code, or OpenCode and paste in this sentence:

```text
Install all 26 Boya skills for me from https://github.com/DylanChiang-Dev/BOYA-skills, not just reference-check. First work out the current agent environment and the available skills directory, tell me which paths you will write to, and run the installation only after I confirm.
```

Common target paths:

- OpenCode: `.opencode/skills/` in the current workspace
- Codex: global `~/.agents/skills/`; within a project `.agents/skills/`; if you use Codex's built-in `$skill-installer`, it may also write to `$CODEX_HOME/skills/` (commonly `~/.codex/skills/` by default)
- Claude Code: global `~/.claude/skills/`; within a project `.claude/skills/`

Only when you want a single skill should you change "all 26 Boya skills" to a specific skill name, for example `reference-check`.

### Option 3: use the installer (repeatable, keeps your changes)

Some skills link to the repository's `knowledge/` (knowledge cards) and `templates/`, and copying only `skills/` breaks those links. The installer installs them together, including the English versions under `knowledge/en/` and `templates/en/`, and keeps the files you have changed when updating:

```bash
git clone https://github.com/DylanChiang-Dev/BOYA-skills.git
python3 BOYA-skills/scripts/install.py --target ~/.claude/skills --dry-run   # see which paths will be written first
python3 BOYA-skills/scripts/install.py --target ~/.claude/skills
```

Replace `--target` with your agent's skills directory; knowledge cards and templates go one level above it (for example `~/.claude/knowledge/`). Files you have changed are not overwritten, and the new version is saved alongside as `.boya-new`; only files that the new version has removed and you have not changed are cleaned up. Common directories (Cursor and Gemini CLI follow the settings of the community tool `skills` CLI 1.10.1, checked 2026-12-04):

| Agent | Global | Within a project |
|---|---|---|
| Claude Code | `~/.claude/skills` | `.claude/skills` |
| Codex | `~/.agents/skills` or `${CODEX_HOME:-~/.codex}/skills` | `.agents/skills` |
| OpenCode | — | `.opencode/skills` |
| Cursor | `~/.cursor/skills` | `.agents/skills` |
| Gemini CLI | `~/.gemini/skills` | `.agents/skills` |

For other agents that support "a folder with `SKILL.md` as its entry," point `--target` at the skills directory its documentation names. You can also use the community tool `npx skills add DylanChiang-Dev/BOYA-skills --agent <agent> --skill '*'` (confirmed on 2026-12-04 to list every skill), but it copies only the skill directories, and the knowledge cards and templates have to be added as described above.

### Option 4: copy the whole set of skills by hand

Any skill directory that contains `SKILL.md` is recognized. When copying by hand, also copy the repository's `knowledge/` and `templates/` to the level above the skills directory (for example `~/.claude/knowledge/`); otherwise the links from skills to knowledge cards and templates break.

**OpenCode workspace install**

```bash
git clone https://github.com/DylanChiang-Dev/BOYA-skills.git

mkdir -p .opencode/skills
cp -r BOYA-skills/skills/* .opencode/skills/
```

After installing you should see all 26 Boya skills; start from `boya`. If your environment also has a fully automatic research agent, do not use it in place of Boya's hard gates for human decisions.

**Codex global install (available to all projects)**

```bash
git clone https://github.com/DylanChiang-Dev/BOYA-skills.git

mkdir -p ~/.agents/skills
cp -r BOYA-skills/skills/* ~/.agents/skills/
```

If your Codex explicitly loads skills from `$CODEX_HOME/skills/`, use this instead:

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -r BOYA-skills/skills/* "${CODEX_HOME:-$HOME/.codex}/skills/"
```

**Codex project install (current project only)**

```bash
mkdir -p .agents/skills
cp -r BOYA-skills/skills/* .agents/skills/
```

Once installed, in Codex you can call a skill explicitly, as in `$reference-check`, or trigger it in natural language, for example: "Check whether these references are real."

**Claude Code global install (available to all projects)**

```bash
mkdir -p ~/.claude/skills
cp -r BOYA-skills/skills/* ~/.claude/skills/
```

**Claude Code project install (current project only)**

```bash
mkdir -p .claude/skills
cp -r BOYA-skills/skills/* .claude/skills/
```

Once installed, trigger skills in Claude Code in natural language, for example: "Check whether these references are real."

## 🌐 Using Boya in English

From 2.6.0, English-speaking users can use the whole of Boya without reading Chinese (for what has been tested, see the 2026-12-13 row of [`VERIFICATION.md`](VERIFICATION.md)).

- **Invoke in English**: the description of every skill carries English trigger phrases, for example "check my references," "review my paper," "take me through my research"; `ROUTER.md` lists them too.
- **Replies in English**: the shared preflight has a language rule: whatever language you write in, the reply uses it. Fixed labels such as Must fix / Debatable / Misreading or Verified / To be supplied follow [`knowledge/en/output-glossary.md`](knowledge/en/output-glossary.md).
- **English templates and knowledge cards**: [`templates/en/`](templates/en) has 17 English templates, and [`knowledge/en/`](knowledge/en) has the English knowledge cards and a card of symptoms in English academic writing.
- **What has not changed**: the rule files that agents read (`SKILL.md`, `references/`) exist in Traditional Chinese only, and the rules, hard stops, and requirements to keep a trail are the same in every language. The terminal output of scripts bundled with skills is still in Chinese, and the agent reports it in English.

Things to try:

```text
boya, I'm new to research and don't know where to start. Take me through it.
```

```text
Check every reference in this list one by one and keep the evidence for each query.
```

```text
Strictly review this chapter before I hand it to my advisor. Don't praise me.
```

## 🔬 Real cases

The 1.0 workflows were all run on **real research material**, with the pitfalls they exposed written back into the rules. Most were run on the author's own master's thesis, a real demonstration of the whole workflow chain. The case write-ups are in Chinese.

From 2026-12-18, Boya no longer labels skills as Draft, Beta, or Stable; changes ship as new versions. What the skills and features added since then have been run on, and what they have not, is recorded as it is in [`VERIFICATION.md`](VERIFICATION.md).

| # | Case | Result in one sentence |
|---|---|---|
| 001 | [reference-check on the author's master's thesis](examples/2026-06-12-master-thesis-case.md) | Checked all 47 entries and caught **3 mispasted DOIs**, 1 wrongly split name, and 11 incomplete sources, with a public errata table |
| 002 | [literature-analysis on the thesis literature](examples/2026-06-13-litmatrix-thesis-litreview.md) | Grouped 5 heterogeneous works into a matrix; exposed "citing context ≠ topic / group heterogeneous material" |
| 003 | [manuscript-review of a teaching chapter](examples/2026-06-13-selfreview-teaching-chapter.md) | Exposed "mismatched manuscript type / evidence out of scale with the claim / absolute claims" |
| 004 | [thesis-defense-prep simulating the thesis defense](examples/2026-06-14-defenseprep-thesis.md) | Layered real exam questions; exposed "misjudged stage of the thesis / missed transferability of qualitative work" |
| 005 | [research-question on a cross-strait relations topic](examples/2026-06-14-topicrefine-cross-strait.md) | Hit a feasibility red light (data behind closed doors) and showed how to change the approach and keep the question |
| 006 | [research-design reviewing the thesis design](examples/2026-06-14-methoddesign-thesis.md) | Exposed "think through how subjects are stratified / AI plays an interviewee too obligingly" |
| 007 | [paper-outline reviewing the thesis skeleton](examples/2026-06-14-outlinebuilder-thesis.md) | Exposed "the illusion of completeness (complete ≠ a line of argument) / missing warrants" |
| 008 | [academic-revision scanning the thesis for AI tone](examples/2026-06-14-styletune-thesis.md) | The introduction of a thesis about GenAI itself reads as AI-generated; exposed "the professional disguise of AI tone" |
| 009 | [ai-use-disclosure for heavy AI collaboration](examples/2026-06-14-aidisclosure-heavy-ai-use.md) | Exposed "under heavy use, AI is reluctant to say so" |
| 010 | [bilingual-abstract for the thesis abstracts](examples/2026-06-14-abstractbilingual-thesis.md) | Caught "the official keywords in the two languages do not line up / 'significant' is a statistical term, do not carry it over blindly" |
| 011 | [citation-format on the thesis references](examples/2026-06-14-citeformat-thesis.md) | Confirmed "verify first, format second: an unchecked list is wrong data in handsome packaging" |
| 012 | [boya navigating the full research workflow](examples/2026-06-14-researchroadmap-workflow.md) | Caught the worst regression, "a machine that reads out the table of contents"; work backward from outputs, not in linear order |
| 013 | [journal-fit for the thesis against a public administration journal](examples/2026-06-18-venuefit-thesis-jpa.md) | Confirmed "do not invent author guidelines" and "judge the manuscript type first when turning a thesis into an article" |
| 014 | [theoretical-framework for a Japan–Taiwan semiconductor study](examples/2026-06-21-framework-jasm.md) | Fixed the anchoring procedure: no framework salad, no invented weight-bearing literature, a hard GATE for the main framework |
| 015 | [paper-outline for a theoretical paper on silicon sampling](examples/2026-06-27-outlinebuilder-silicon-sampling.md) | Tested topic sentences first in forward construction and hit two pitfalls of theoretical argument |
| 016 | [literature-search on a Chinese-language topic, end to end](examples/2026-06-30-litdiscovery-genai-assessment-taiwan.md) | Exact Chinese titles looked up in reverse hit real DOIs; completed the chain from prospecting to tiering to venue checks |
| 017 | [theoretical-framework for Taiwan's carbon fee policy](examples/2026-06-30-framework-carbon-fee-policy.md) | Completed the policy-analysis branch: policy problem, dimensions of analysis, evaluation criteria, policy costs, and the GATE |
| 018 | [journal-fit for an English higher-education assessment paper against JALT](examples/2026-06-30-venuefit-jalt-genai-assessment.md) | Checked the JALT submissions page; confirmed that an article page is not the author guidelines, and that AI disclosure and APA 7 have to go back to real sources |
| 019 | [claim-audit on Taiwan carbon fee claims, plus approved local revision](examples/2026-07-14-claim-audit-carbon-fee.md) | One fee rate supported, one methods claim unsupported and blocked; only the approved third of the blocks was changed, and the original was not overwritten |
| 020 | [research-record resuming the carbon fee case, plus a boya onboarding walk-through](examples/2026-07-14-research-record-boya-onboarding.md) | Materials stored as pointers only, decisions split into pending / confirmed, unknowns still open; no repeated questions once a newcomer has said enough |
| 021 | [experiment-design / experiment-analysis examining an AI-for-science experiment in Nature](examples/2026-12-02-experiment-review-robin.md) | Caught two misalignments in a published comparison, and refined the rule that "without preregistration everything is exploratory" as too coarse |

## 🧱 Design principles

- **Human-in-the-loop**: the highest principle of the whole library. The workflow calls up the next step automatically, and makes a hard stop at every gate that only you can decide. This is the line between boya and a "fully automatic paper machine," and every principle below serves it.
- **Single-file skills**: each skill is one `SKILL.md` that can be read and changed. You are welcome to fork it into a version for your field.
- **No fabrication**: every skill has the hard rule built in: "if not found, mark it; if unsure, say so."
- **Use, sharpen, write**: every skill is first run on real material, and the pitfalls are written back into the rules before the version number goes up. No frameworks built behind closed doors.
- **Chinese first, usable in English, humanities and science alike**: designed for Chinese-language research settings (including the citation and policy context of academia in Taiwan), and from 2.6.0 it can be invoked in English with English output. Interviews, texts, and policy research in the humanities and social sciences, and experiments and evaluation in science, engineering, and computational research, all have matching procedures.
- **Fixed in advance, reported as it is**: experiments lock their decision rules before the formal run, changes after locking leave a deviation record, and results that did not pass are written up.
- **A light reference layer**: `VERIFICATION.md` gathers the tested evidence; `knowledge/` holds quick-reference cards on venues, academic writing, and experiments with large language models; `templates/` holds fill-in skeletons for papers and defenses. Each has an English version under `en/`.
- **A verifiable version contract**: `skills-manifest.json` fixes the version number, the 26 technical IDs, the roles, and the order of the workflow, for Desktop, the website, and the book manuscript to check against.
- **No heavy automation framework**: no `_shared/` fragments, no `manifest.yaml` shard loading, no long-running multi-agent orchestrator; only when a skill really grows too long to read is a small amount of shared material moved out.

## 💬 Join the discussion

For bugs, public questions, and feature suggestions, use [GitHub Issues](https://github.com/DylanChiang-Dev/BOYA-skills/issues). The Telegram group remains free. If you want installation and usage help directly from the author and briefings on new versions, you can join the [BOYA author support group (CNY 199 per year)](https://boya-website.pages.dev/zh-hant/community/). The Skills themselves are always free under MIT.

## ⭐ Star history

If this repository has helped you, give it a star, so that more graduate students stuck in a thesis with nobody to talk it through with can find it.

[![Star History Chart](https://api.star-history.com/svg?repos=DylanChiang-Dev/BOYA-skills&type=Date)](https://star-history.com/#DylanChiang-Dev/BOYA-skills&Date)

## 🏷️ Version strategy

| Version | Meaning |
|---|---|
| `0.0.X` | A polishing round: any skill revised after a real test bumps the last number |
| `0.X.0` | A new skill released or the workflow structure adjusted bumps the middle number |
| `1.0.0` | The stable version of the full set of skills |
| `2.0.0` | Plain technical IDs, hand-off from the single boya entry point, structured model regression, and deterministic query tools |
| `2.1.0` | Claim-to-source audit, the optional research file, approved local revision, and one-question-at-a-time onboarding; 17 skills in all |
| `2.2.0` | Humanities and science alike: added experiment design with preregistration and run records with interpretation (Draft); boya routes by type of research, with pass checklists and independent checks; a checklist for experiments with large language models; 19 skills in all |
| `2.3.0` | The paper-writing toolchain: six new skills (Draft) for reviewer responses, research figures, research code, tracking new papers, systematic reviews, and paper-to-patent drafts; the outline can draft one section at a time from the author's material; tools for conference review, submission file checks, full-text consistency, and LaTeX checks; 10 writing skills passed model tests; an installer and a privacy check; 25 skills in all |
| `2.4.0` | Claim-strength calibration: academic revision can check in both directions for claims that are too weak or too strong, compare the original with the revision, and take stock of a full text section by section; matching rules for reviewer responses, abstracts, review, venue fit, and outline; pipeline calibration for experiment design, attribution checks, separation of revising from acceptance, and layered audit conclusions (all Draft) |
| `2.5.0` | A library of figure templates: 36 original templates (8 with an R version, with demo data and previews), profiling the data before choosing a figure, comparing two ways of drawing, converting font size at final width, and reconciling against the figure list (all Draft); added the borrowing assessment for Best-Paper-Writing-Skill |
| `2.6.0` | English invocation: English trigger phrases for all 25 skills, a language rule in the shared preflight (reply in the language the user writes in); an English glossary of fixed labels, 17 English templates, English knowledge cards, and a card of symptoms in English academic writing; an English routing quiz and one English case per skill; all four READMEs aligned and an English user guide added (all Draft) |
| `2.7.0` | No more Draft / Beta / Stable validation states: changes ship as new versions, and what has been run is recorded as it is in the validation log. Fit to the venue adds a clean-up check before publishing LaTeX source (hidden passages, author notes, old files, `.git`); the research-figure checker also flags whole-figure raster images, excess white space, and figure text much smaller than the caption |
| `2.8.0` | Promotion after publication (drafts social media posts, blog posts, project pages, talk scripts, and code READMEs once the paper is public; checks the timing of disclosure first, never claims more than the paper, never posts for the author), bringing the set to 26 skills; an optional ML conference style pack (writing checks and figure style, suggestions only); claim auditing adds a paragraph-by-paragraph mode for long manuscripts |
| `2.9.0` | Output records: when a program draws a figure or builds a table, a record is saved beside it with the command, hashes of the data and code, and package versions, so you can later see which file has changed. Pre-delivery check: goes through output records, numbers, figures, quotations and primary material, whether references exist, and whether sources support the claims, in that order; it lists problems and changes no files |
| `2.9.1` | Fixes after running the pre-delivery check with two models: a check delivers a list only, a percentage counts as checked only with its arithmetic, query caches no longer land in the research folder, and running a program to make a table leaves an output record without repeating a password the user pasted |

Every version gets a git tag, and the changelog is in [`MEMORY.md`](MEMORY.md#changelog).

## 📄 License and acknowledgments

**MIT License** (copyright Dylan Chiang 蔣濤): free to use, modify, and redistribute, including commercially, as long as the copyright notice is kept.

The thinking behind the workflow was inspired by the following public projects and research, with thanks:

- [**academic-research-skills**](https://github.com/Imbad0202/academic-research-skills) (ARS): the direction of integrity gates and citation verification
- [**Supervisor-Skills**](https://github.com/HKUSTDial/Supervisor-Skills) (HKUST): the idea of encoding an advisor's judgment as skills, and of reviewing your own work before submission (simulated review)
- [**RW Research Skill**](https://github.com/rolandwonglonam/rw-research-skill) (Roland Wayne): inspiration for the research state file, claim-to-source audit, hash-based local revision, and one-question-at-a-time onboarding; Boya rewrote these originally under its own human-in-the-loop boundary and MIT terms, without copying its Apache-2.0 text or code
- **The AI Scientist** (Lu et al., 2024, [arXiv:2408.06292](https://arxiv.org/abs/2408.06292), Sakana AI): the failure modes of fully automated research
- **Zhao et al. (2026)**: large-scale evidence on hallucinated citations
- [**EvoScientist**](https://github.com/EvoScientist/EvoScientist) (Apache-2.0): inspiration for "set the acceptance checklist first, have an independent checker verify it, redo at most three rounds" and "turn experience from use into proposals for changing skills, effective only once a human approves"; rewritten originally under the human-in-the-loop boundary, with no text or code copied
- **Gottweis et al. (2026)**, *Accelerating scientific discovery with Co-Scientist*, Nature, [doi:10.1038/s41586-026-10644-y](https://doi.org/10.1038/s41586-026-10644-y): pairwise debate between candidates with the order swapped to reduce position bias, the researcher's own ideas entering the same contest, and breaking a hypothesis into premises verified one by one
- **Ghareeb et al. (2026)**, *A multi-agent system for automating scientific discovery*, Nature, [doi:10.1038/s41586-026-10652-y](https://doi.org/10.1038/s41586-026-10652-y): controlled evidence of mass fabrication of references once literature search is removed, the limits on accuracy when AI runs multi-step analyses, and comparison on the same field with general off-the-shelf tools
- **Aygün et al. (2026)**, *An AI system to help scientists write expert-level empirical software*, Nature, [doi:10.1038/s41586-026-10658-6](https://doi.org/10.1038/s41586-026-10658-6): keeping separate test data when searching many versions automatically, and ruling out leakage of scoring information
- [**academic-claim-calibration**](https://github.com/Qin-jiahao/academic-claim-calibration) (Qin-jiahao, MIT) and its upstream [**anti-defensive-writing-Skill**](https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill) and [**oral-paper-skill**](https://github.com/Adkid-Zephyr/oral-paper-skill) (Adkid-Zephyr): inspiration for calibrating claim strength in both directions, sentence-by-sentence handling marks, and comparing the strength of the original and the revision; rewritten originally, without the upstream practices of selective reporting
- **Nam, Yoon, et al. (2026)**, *ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI*, [arXiv:2609.19644](https://arxiv.org/abs/2609.19644) (Google Cloud AI Research): calibrating the evaluation pipeline with public models, attributing gains to the proposed design and not to generic tricks, separating reading for revision from reading for acceptance, and layered integrity audits; its fully automatic closed loop is the opposite of Boya's human-in-the-loop principle and is not adopted
- [**vivid-illustration-skill**](https://github.com/yjz211/vivid-illustration-skill) (yjz211): inspiration for looking at the data before choosing a figure, comparing two ways of drawing first, requiring a data basis for statistical layers, converting font size at final width, at most three rounds of figure fixes, and two candidate architecture diagrams for the author to choose from; its license forbids derivative works, so Boya borrowed methods only and wrote everything originally
- [**FriendsDontLetFriends**](https://github.com/cxli233/FriendsDontLetFriends) (Chenxin Li, MIT): inspiration for the checks on "which figures not to draw this way, and what to use instead"; the code, demo data, and previews of Boya's figure template library are all original
- [**writing-guide**](https://github.com/zlab-princeton-internal/writing-guide) and [**figure-guide**](https://github.com/zlab-princeton-internal/figure-guide) (Zhuang Liu, Princeton): inspiration for the clean-up check before publishing LaTeX source, figure rules such as vector output and figure text no smaller than the caption, the optional ML conference style pack, and promotion after publication. These repositories have no license file; Boya borrows only the ideas and writes and implements everything originally, without copying their text or example figures
- [**Claude Science**](https://www.anthropic.com/news/claude-science-ai-workbench) (Anthropic): inspiration for traceable outputs and a second pair of eyes before delivery. We have read only the official introduction; the record script and the check order in Boya are original, and Boya only lists problems without editing the manuscript
- [**Sida Peng's public research notes**](https://pengsida.notion.site/c1a22465a0fa4b15a12985223916048e): inspiration for methods of paragraph writing (topic sentence first, reverse outlining); only the ideas were borrowed, and the rules and prose are original

> Only directions of thought and ways of framing problems were borrowed. **Prompts, structure, and cases are all original**: no content paraphrased, no prompts copied, no screenshots used. That sense of proportion is also the academic integrity this library holds to.
