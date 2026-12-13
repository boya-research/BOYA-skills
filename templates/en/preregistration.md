# Preregistration: <one sentence stating what is to be shown>

> How to use: replace <…> with your real content. For fields you do not know, write "To be supplied"; do not ask AI to guess. This file is drafted by `experiment-design` and locked only after you confirm it. After locking, this file is not changed; changes are written into the deviation records of [experiment-log.md](experiment-log.md).

- Status: To be locked / Locked
- Version: <0.0.1>
- Author and reviewer: <…>

## 1. The one sentence to be shown, and its nature

- The sentence: <…>
- Nature: Confirmatory / Exploratory
- Type of study: Lab / Field / Survey experiment / Computational experiment / Model evaluation / Simulation

## 2. Conclusion table

| Comparison | What we say if the result leans this way | What we say if it leans the other way | Main experiment? |
|---|---|---|---|
| <A vs B> | <…> | <…> | Yes / No |

- Premise hypotheses: <which one is the premise of the later hypotheses; which hypotheses are downgraded to descriptive if it does not hold>

## 3. Design

- Task alignment: the treatment does <…>; the reference does <…>; inputs <same / different, differing in…>; measure <…>
- What varies: <…>
- What is held fixed (and how): <sample list (frozen file and hash), random seeds, auxiliary steps, scorer version…>
- Unit of inference: <participant / item / event / batch / seed>
- Sample and inclusion rules: <…; sampling seed <…>, no swapping or topping up after sampling>

## 4. Metrics and decision rules (fixed in writing)

| Hypothesis | Metric and formula | How it is aggregated | Threshold or equivalence bound | Handling of multiple comparisons |
|---|---|---|---|---|
| H1 | <…> | <…> | <…> | <…> |

- Weighting and aggregation at each level: <how people / items / grouping units / events are each weighted, and at which level averaging happens first>
- Baseline: <…; for a specialized system, also add "a general off-the-shelf tool doing it directly">
- Upper reference or noise floor: <…>
- Handling of missing values, refusals, and malformed output: <…>

## 5. Tuning and testing

- Data used for tuning: <…>
- Data used for testing: <…; not opened before locking>
- Test data opened only once at the very end: <…>
- Selection rule and the number of versions expected to be tried: <…>
- Leakage check: <whether information used for scoring or answers is mixed into the inputs; whether a pretrained model may have seen the test data>
- Design premises and how they are checked: <premise 1: … / how to check>

## 6. Human comparison for automatic scoring

- Sampling: <number, stratification>
- Annotators: <…>
- Agreement measure and threshold: <…>; categories below the threshold: descriptive only

## 7. Trial run and cost

| Item | Quantity | Measured unit price | Estimated total | Limit |
|---|---|---|---|---|
| <…> | <…> | <to be measured / measured value and date> | <…> | <…> |

- Cost approved by, and date: <…>

## 7.5 Can the difference be seen at all (trial-run estimate)

- Noise reference: <for example, the gap between random halves of the same group>; expected gap: <…>; number of grouping units: <…>
- Judgment: <enough / not enough; if not enough, how to change it or downgrade to exploratory>

## 8. Exploratory analyses (descriptive only)

- E1: <…>

## 9. Results already seen before locking

- <trial runs, earlier calculations, numbers shared by others; state what was seen>

## 10. Ethics, permissions, and sources of data

- <participant consent, personal data, terms of use for the data, ethics review>

## 10.5 Large language model settings (fill in when used; check item by item against knowledge/en/ai-experiments.md)

- Model, version, channel, reasoning settings, temperature, seed, output limit: <…>
- Hash of the prompt template; hash of the frozen list: <…>
- Rules for failures and re-asking; rules for cleaning labels the model adds on its own: <…>
- Annotation or scoring model: human data used to choose the model <…>; human data used for validation <…>; how items are shuffled and blinded <…>
- Risk that the model has seen the answers: <…>

## 10.6 Checks before locking

- Blind-write test: <who or which model wrote the code reading only this file; comparison of results; what had to be added>
- Calibration on fake data: <false-alarm rate on fake data with no difference>

## 11. Locking record

- Date locked: <…>
- Locked by: <…>
- Hash of this file (SHA-256): <…>
- List of inputs with their hashes or versions: <…>
