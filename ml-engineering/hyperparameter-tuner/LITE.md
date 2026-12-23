---
name: hyperparameter-tuner-lite
description: Drive Optuna Bayesian hyperparameter optimization. Triggers on "Optuna", "TPE sampler", "MedianPruner", "trials_dataframe", "search space from Config.yaml".
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ml-engineering

lite: true
full_version: hyperparameter-tuner/SKILL.md
language: en
---

# Hyperparameter Tuner (Lite)

> Condensed version. Load `hyperparameter-tuner/SKILL.md` for the full workflow.

Drives seeded Optuna studies: TPE sampler, MedianPruner, objective function, trials dataframe, and best-trial
re-training.

## Top 3 Workflow Steps

1. Load `Configs/Config.yaml`, build `optuna.study.Study` with `TPESampler(seed=...)`, and attach a `MedianPruner`
   (or `HyperbandPruner` for multi-fidelity).
2. Define `objective(trial)` — suggest parameters, train, `trial.report(metric, step)`, check `trial.should_prune()`,
   return the validation metric; run `study.optimize(objective, n_trials=N, timeout=T)`.
3. Persist `study.trials_dataframe()` to `Aggregated/OptunaTrials.csv`, log the best trial, then re-train and save
   the model with the best parameters.

## Top 3 Key Rules

1. **Seeded and pruned** — `TPESampler(seed=...)` for reproducibility; `MedianPruner` by default; the objective MUST
   call `trial.report` and `trial.should_prune()` or pruning silently never fires.
2. **Persist the trials dataframe** after optimization ends — it is the audit trail for every tuning decision.
3. **Reference only the real Optuna API** at https://optuna.org — never an invented parameter name.
