# Running experiments with large language models: a checklist

> Shared by `experiment-design` and `experiment-analysis`. It applies to model evaluation, using models to simulate populations or communities, using models as annotators or scorers, and using models to try out methods at scale. Every item is "fixed in writing at design time, recorded at run time." For values you do not know, write "To be supplied"; do not fill in prices, versions, or quotas from memory.

## 1. Model and call settings

- Record the model name and version, the provider and the channel used for calls, the reasoning effort or whether reasoning is turned off, the temperature, the seed, and the output limit. Reasoning uses up the output budget; when answers are cut off, check this item first.
- Change only the one model being compared. Auxiliary steps such as judging stance, classifying, or selecting people stay on one fixed model and do not change along with it.
- Switching models, channels, or reasoning settings midway is a deviation and goes into the deviation record.

## 2. Prompts and inputs

- Freeze the prompt template and record its hash. The full prompt of every call can be reconstructed, and where necessary the hashes are checked call by call to confirm that conditions differ only in the one thing being compared.
- The list of participants, personas, or items is frozen in advance into one file shared by all conditions. Later updates to the platform or database do not enter a locked experiment.
- Whether labels or statements the model adds on its own (for example, "this is simulated content") are removed, and how, is fixed in writing before the run and spot-checked; the original output is kept.

## 3. Failures and resuming

- Connection failures and rate limits do not count as an attempt. The number of re-asks for malformed output and the rules for them are fixed before the run, and the original output of every attempt is kept.
- When malformed output is simply discarded, first look at whether what is being thrown away is one particular kind of answer (for example, "don't know"), so that the results are not pushed to one side.
- Requests blocked by the provider and items that fail repeatedly are recorded as missing at the smallest unit, with the count reported. One failed item does not invalidate the whole batch.
- When resuming after an interruption, do not rerun units that are already complete, and confirm that the resumed results are comparable with an uninterrupted run.

## 4. Models as annotators or scorers

- First choose the annotation model with a small batch of human answers, then validate it with a different batch of human answers. The same batch cannot be used both to choose and to validate, nor both to revise the prompt and to validate.
- Report agreement by category, by language, and separately for real and model-generated content. If the model never produces a certain category, write that into the limitations and do not interpret that cell as a result.
- Real content and model-generated content are shuffled into the same batch with the source hidden. When batches have to be separate, state how they were formed.
- The context shown during annotation has to be the same on both sides (for example, both include the post being replied to). A difference in context can by itself change the scores.
- Compare against another annotation model, in full or on a sample, and report whether the main conclusions change.

## 5. Model-generated people and simulation

- Synthetic personas are not real people, and simulated output is not real public opinion or real human behavior. All outward-facing text is written on that basis.
- The population, task, and context on the simulated side and on the real side are compared item by item. Where they do not match, list it in the limitations.

## 6. The model may have seen the answers

- Check the model's training cutoff against the dates of the test data, events, and items. Where it may have seen them, say so.
- Items whose answers were seen while the approach was being set do not count toward the score. Test only on items designated in advance whose answers have not been seen, and test only once.
- "Conditions may be calibrated on real data; results may not be tuned to the real answers." Calibration can use only data that existed before the result occurred.

## 7. Cost and quota

- Measure the unit price in a trial run. At large volume, cache hits change the unit price, so the measured value governs.
- Write down the cash stop line and the account's cumulative quota. When the quota runs out the whole batch is interrupted, so confirm the remaining quota before the run.
- Raise concurrency step by step, and stop at the level at which requests start being rejected.

## 8. Common errors of interpretation

- Several models agreeing does not mean the cause lies in the models. The pipeline they share (task, prompt, annotation method) can produce the same result.
- Switching to a stronger model is one comparison. It can answer only "does switching models improve things," and cannot by itself prove that the cause is model size.
- If one comparison changes the task, the inputs, and the annotation context all at once, the result can be attributed only to "this whole bundle of changes."
