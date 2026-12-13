# Experiments for science and engineering conferences: combinations of evidence and discipline in running them

> Shared by `experiment-design`, `experiment-analysis`, and `paper-outline`. Draft (2026-12-04). Borrowed from: the three experiment questions of RPWS, evidence design and experiment discipline in CCFA-Skills, the run rhythm and reflection checkpoints of EvoScientist, reproducibility reporting in academic-research-skills (method only), and the experiment journal of nature-skills. Every item is "chosen according to the claim"; not every paper has to do them all.

## 1. Three questions an experiment has to answer

1. **Does it beat strong baselines?** Compare with the strongest and most recent public methods, not only weak baselines, under the same data split, preprocessing, evaluation settings, and tuning budget.
2. **Which design choice brings the improvement?** For each key design choice, run an ablation that removes, replaces, or switches it off; for modules that are coupled, run interaction ablations.
3. **Does it hold in harder settings?** Out-of-distribution data, noise, larger scale, or stricter constraints; report the boundaries of both success and failure.

Every experiment maps to one claim of the paper. For an experiment that maps to no claim, consider moving it to the appendix or not running it.

## 2. Common forms of evidence by field (candidates, not requirements)

| Field | Common evidence |
|---|---|
| Machine learning | Strong and simple baselines, ablations, multiple seeds and statistics, compute cost, hyperparameters, robustness, scaling behavior, diagnostic analysis |
| Computer vision, multimedia | Visual comparisons, failure cases, analysis by category or of hard cases, fair image or video settings, user studies where needed |
| Natural language processing | Multiple datasets, human evaluation and agreement, prompt and decoding settings, checks for data contamination, error analysis |
| Databases, systems | Throughput and latency, scalability, different workloads, resource usage, comparison with mature systems, reproduction scripts |
| Security | Threat model, attack and defense settings, real cases, ethics and disclosure process |
| Software engineering | Real projects, benchmark suites, statistical tests, manual validation, threats to validity |

## 3. Rhythm of running

- **Run the baselines first**: get a comparable reference point before changing the method.
- **Change only one main variable at a time**: data, model, objective, or training recipe, one at a time; otherwise the effects cannot be told apart.
- **Write the success signal first at every stage**: before running, write down "what, if seen, counts as this step succeeding."
- **Counts and time have a limit**: before the run, the researcher sets the total number of runs and the time. Failures and interruptions also count. An experiment number is never quietly rerun; a rerun gets a new number and a recorded reason.
- **Keep all raw records**: commands, parameters, seeds, versions, hardware, output paths. Negative results and failures are recorded just the same.

## 4. When to stop and take stock (stage reflection)

In the following situations, stop and put together one page for the researcher to look at:

- The baselines are done (there is now a reference point).
- The data, model, or training recipe was changed (other factors may have been mixed in).
- Two runs in a row did not improve the primary metric.
- The results look suspicious (metrics do not match, training is unstable, unexpected regression).

What to put together: what has been completed, which success signals were not reached, which stage is suggested for adjustment, and which stages are suggested for adding (goal, success signal, what to run, expected artifacts). Whether to follow the suggestions is for the researcher to decide.

## 5. Six sections of an experiment report

1. Goal and success criteria.
2. Experiment plan (each stage and its success signal).
3. Setup (data, model, environment, hyperparameters, hardware).
4. Baselines and comparisons (who was compared, and why).
5. Results (tables and figures, with artifact paths; uncertainty and number of repetitions).
6. Analysis, limitations, and next steps (including negative results).

## 6. Reproducibility and benchmark reporting

- Reproducibility: how to obtain the code and data, versions, seeds, computing resources, run time, and the full hyperparameters; for what cannot be made public, give the reason.
- Benchmark reporting: task definition, source and license of the data, annotation and quality control, metric definitions, evaluation protocol, known biases and limitations.

## 7. Experiment journal

One entry per run or per day: date, purpose, what was changed, command and parameters, summary of results, artifact paths, observations and questions. Photos, screenshots, or speech-to-text can be attached to the same entry. The original journal text is kept, and results are not rewritten afterward.
