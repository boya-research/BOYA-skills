# ML conference style pack (optional)

> Shared by `academic-revision`, `manuscript-review`, and `research-figure`. Added 2026-12-18. The ideas come from zlab-princeton-internal's writing-guide and figure-guide (no license file; ideas only, rewritten originally; see the [borrowing record](../../docs/borrowing/2026-12-18-writing-guide.md), in Chinese).

This is one lab's writing and figure preferences for machine learning conferences, turned into an optional checklist. **Apply it only when the author asks for it.** It is not a general rule and does not apply to journal papers or to humanities and social science papers. Every item is a suggestion, never a reason to fail the paper; the venue's official rules for the current year come first.

## How to use it

- Writing: `python3 skills/academic-revision/scripts/latex_lint.py main.tex sections/*.tex --style ml-conference`; results are under `style_suggestions`.
- Figures: `apply_style(pack="ml-conference")` (faint dashed grid, tick and legend labels at body size); use `nice_ticks()` for round tick values. The tools are in `skills/research-figure/scripts/plot_style.py`.
- Review: the conference mode of `manuscript-review` can add the tables below as an extra checklist, listed as suggestions.

## Structure

| Suggestion | Why | Tool code |
|---|---|---|
| Put related work before the conclusion by default, not right after the introduction, unless readers truly need the background first | The motivation in the introduction flows straight into the method | `RELATED_WORK_EARLY` |
| Keep section and subsection titles short (about 1 to 4 words), avoid subsubsections, and merge a lone subsection back into its section | Titles are easy to scan; put the summary sentence at the start of the text | `LONG_TITLE`, `SUBSUBSECTION`, `LONE_SUBSECTION` |
| Analysis sections can use question titles ("Where is the signal?") | More specific than "Analysis" | Manual |
| One point per paragraph, about 5 to 8 lines; merge paragraphs under 3 lines | Readers can say what each paragraph is about in one sentence | Manual (check the compiled layout) |
| Keep the abstract short (about 15 lines in single column) | Readers start with the abstract | Manual |
| No method details in the introduction (data versions, tools, hyperparameters) | The introduction covers problem, motivation, and contributions | Manual |
| The conclusion goes beyond the abstract with implications, interpretation, or next steps | Restating the abstract wastes space | Manual |
| Show failure cases (the appendix is fine) | Papers that show only successes are harder to trust | Manual |
| No single line spilling onto the next page; trim paragraphs that end with 1 to 3 words | A clean layout | Manual (check the PDF) |
| Use the full page limit of the main text | Per the current venue rules; the author decides | Manual |

## Citations and wording

| Suggestion | Why | Tool code |
|---|---|---|
| Match the usual size of the reference list in the field (mainstream topics often have 60 or more) | A reminder only. **Never add unrelated or unread papers to reach a number**; new references go through `reference-check` | `FEW_REFERENCES` |
| "Commonly assumed" or "widely believed" needs a citation | Reviewers will ask "believed by whom" | `UNCITED_CONSENSUS` |
| No contractions (isn't becomes is not) | Formal register | `CONTRACTION` |
| Do not call your own contribution novel, critical, or great | It does not make readers believe you more; say what you did | `SELF_PRAISE` |
| Keep only one or two dashes in the whole paper | Use a colon, comma, parentheses, or a new sentence | `DASHES` |
| One decimal place for most percentages, consistent throughout | The second decimal of 81.23% rarely means anything | `PRECISION` |
| One tense per section (mostly simple present) | Reads steadily | Manual |
| Spell out abbreviations at first use; keep model names and italic e.g. consistent | Consistency | Manual (see also the consistency mode of `claim-audit`) |

## Appendix

- The appendix follows the same standards; add a table of contents when it runs past about 5 pages.
- No page with one small figure and large white space; no section that is only a figure or table without text.

## Figures and tables

| Suggestion | Tool |
|---|---|
| Sans-serif text in figures, close to the caption size, slightly larger is fine, never much smaller | `audit_figure.py --caption-pt` |
| Vector PDF for data figures, with white space cropped | `audit_figure.py` |
| Line and scatter plots slightly wider than tall; faint dashed grid; round tick values | `apply_style(pack="ml-conference")`, `nice_ticks()` |
| Sharp-cornered bars; no vertical lines in tables | Manual |
| Diagrams: thin black box borders, thin pure black arrows, no bold for whole categories; show several layouts side by side for the author to choose | Manual (the candidate step of `research-figure`) |
| Key figures span the full width, one concept per row, near where they are first mentioned | Manual |

**Not adopted**: the specific color codes and the red-yellow-green heatmap recommended by the source guide. The first is that lab's taste and a copyright risk; the second is hard for colorblind readers. Colors follow the colorblind-safe palette of `research-figure`.
