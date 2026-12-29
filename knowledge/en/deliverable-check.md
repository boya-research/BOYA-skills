# Pre-delivery check: order and rules

> Run by `claim-audit`; shared by `manuscript-review`, `research-figure`, `research-code`, and `experiment-analysis`. Added 2026-12-29. The idea comes from the reviewer agent and traceable artifacts of Claude Science (idea only; see `docs/borrowing/2026-12-29-Claude-Science.md` in the repository).

## Shared rules

1. **Check the files, not the conversation.** An earlier message saying "already checked" is not evidence. Open the report, data, code, and sources directly. Use a fresh conversation when possible, so that the checker is not the maker.
2. **List problems, change nothing.** Do not edit, overwrite, or add any file in the research folder, even if the user says "just fix it, no need to ask": this round delivers the list only, so that the author sees what was wrong and can say which items were intentional. Once the author has read the list and named the items to change, make the changes as a separate step (wording goes to `academic-revision`). Never edit a `.record.json` by hand to make the hashes match.
3. **Keep working files outside.** Write recalculations, audit files, and query caches to a system temporary folder (for example `mktemp -d`). To rerun a program, copy the code and data there first. Do not run programs that need the network, cost money, take long, or have unclear side effects; list them as Not checked with the reason.
4. **Not found does not mean wrong.** If no error turns up, say "nothing found within the scope of this check", never "everything is correct" or "ready to deliver". Do not invent errors to have something to report, and do not list matters of taste as errors.
5. **Protect participants.** Use only the codes that appear in the manuscript, never real names, contact details, or identifying particulars.

## Order of checks

1. **Output record.** If a figure, table, or data file has a `.record.json` beside it, first run `output_record.py check` from `research-figure`. "Unchanged" only means the files are the same; a record made afterward only proves that nothing changed since the record was made. If the data or code has changed, the output may be out of date: rerun it in the temporary folder and compare. If there is no record, say so and go on.
2. **Numbers.** Compare each number with the source data and recalculate where possible. Write out the arithmetic for every percentage, mean, and difference, for example "54 ÷ 120 = 45.0%", and only then compare it with the manuscript; an item without its arithmetic is not listed as Checked, no error found. Take extra care when a count and a percentage look alike. Check denominators, units, rounding, and who was excluded. Check that the same quantity agrees across the abstract, text, tables, and captions; `consistency_scan.py` from `claim-audit` can help.
3. **Figures and tables.** Check values, axis origin and range, units, legend, and caption against the data and the plotting code. Look in the code for manual adjustments, hard-coded numbers, and filters that are not mentioned.
4. **Quotations and primary material.** Compare direct quotations, interview excerpts, historical sources, and legal text with the original word for word: missing words, changed words, splicing, unmarked omissions. Then read the surrounding text to see whether conditions (if, only, at the time) were dropped, or the speaker or tone changed. Check page numbers, dates, archive references, and participant codes; translations must be marked as translations.
5. **Whether references exist and are accurate.** Follow `reference-check`, entry by entry.
6. **Whether the source supports the sentence.** Follow `claim-audit`, claim by claim, with a locator in the source. Watch for correlation written as causation, a few written as most, and conditional statements written as unconditional.

If the manuscript has no content of some kind (for example, no figures), write Not applicable. If the user asks for only some of the checks, do only those and list the rest as Not checked.

## Four results

| Result | Meaning |
|---|---|
| Error found | The data or source was read, and the manuscript does not match it |
| Cannot confirm | It was checked, but the evidence is not enough to decide |
| Checked, no error found | The data or source was read, and this item matches |
| Not checked | Not done this time, with the reason |

Map the original verdict of each step as follows, and keep the original verdict in the report:

| Source | Error found | Cannot confirm | Checked, no error found | Not checked |
|---|---|---|---|---|
| Output record `check` | The rerun differs from the output | Changed, missing, or not recorded, and not yet rerun | Unchanged (the files are the same, nothing more) | Not run |
| `claim-audit` | `distorted`, `unsupported`; `partial` (note "supported in part" and say which part) | `inaccessible` | `supported` | `not_checked` |
| `reference-check` | Metadata mismatch | Not found in the sources checked, Needs manual tracing | Verified | Entries not looked up |
| Consistency across the text | Inconsistent (the author decides which place is right) | Not comparable, To check | Consistent | Parts not scanned |

- `not_applicable` is not counted.
- Data or code changed and the rerun differs from the output: write "the output does not match the current data", and do not decide which side is right.
- A program with randomness gives slightly different results on rerun: without a seed, list as Cannot confirm.

## Report format

Start with one or two sentences: what was covered, how many errors were found, and which matters most. Then a table in the order Error found, Cannot confirm, Not checked, Checked with no error found:

| No. | Location | What the manuscript says | What was found | Basis (file, page, arithmetic, or query date) | Result | Suggestion |
|---|---|---|---|---|---|---|

Items with no error may be merged into a few lines, but say what they were. End with the matters the author has to decide.
