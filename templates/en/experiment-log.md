# Experiment log: <experiment name>

> How to use: filled in with the help of `experiment-analysis`. Write "Not recorded" in fields that are missing, and do not fill them in by guessing afterward. For the preregistration see <path to preregistration.md> (hash <…>).

## 1. Run cards (one per formal run)

### <YYYY-MM-DD> · <what this run does>

- Purpose and the hypothesis it corresponds to: <…>
- Checks before starting: preregistration locked <yes / no>; input hashes match <yes / no>; within the budget limit <yes / no>
- Code version or commit: <…>
- Launch command and configuration file: <…>
- Random seed: <…>
- Data snapshot and hash: <…>
- Model or instrument (name, version, parameters): <…>
- Output location and hash: <…; if there is an output record, give the location of the `.record.json`>
- Actual cost: <…>
- How many versions were tried in this round, and the selection rule: <…>
- Cumulative number of times the test data have been opened: <…>
- Anomalies (interruptions, rate limits, refusals, malformed output, missing values; counts and handling): <…>

## 2. Deviation records

| Date | What changed | Why | Effect on the results | Decided before seeing results? | Results before / after |
|---|---|---|---|---|---|
| <…> | <…> | <…> | <…> | Yes / No | <…> |

## 3. Results table

| Hypothesis | Preregistered threshold | Result | Verdict (Passed / Not passed / Undetermined) | Level (Confirmatory / Controlled, not preregistered / Exploratory / Descriptive) | Source of the numbers | Versions tried | Re-check |
|---|---|---|---|---|---|---|---|
| H1 | <…> | <…> | <…> | <…> | <run card or result file> | <…> | Re-checked / Not re-checked |

## 4. Independent recalculation and re-check

- Who recalculated (person or model) and exactly which materials they were given: <…>
- Differences from the original results, and the reasons: <…>
- The reading adopted for the main result; sensitivity analysis: <…>
- Human re-check: <who, when; if not done, write Not re-checked>

## 5. Corrections

| Date | Original statement | Corrected to | Reason |
|---|---|---|---|
| <…> | <keep the original wording> | <…> | <…> |

## 6. Limitations and items not run

- <scope of the data, limits of the measures, items not re-checked, items not run>
