---
name: forecasting-modeler
description: "Build time-series forecasting models for demand and revenue planning with proper validation, uncertainty intervals, and baseline comparisons. Use this skill when asked to forecast revenue or demand, build a time-series model, validate forecasts honestly, choose between statistical and ML forecasting, or set forecast accuracy targets."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: business-intelligence
tags: [forecasting, time-series, uncertainty, validation, planning]
related: [business-intelligence/cohort-analysis-builder, ml-engineering/hyperparameter-tuner, business-intelligence/anomaly-detection-analyst]
prerequisites: []
outputs: [python, markdown]
difficulty: advanced
estimated_tokens: 1900
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Forecasting Modeler

## When To Use

- Revenue, demand, or capacity needs a forecast for planning.
- A forecasting model must be validated without leaking the future.
- Uncertainty intervals matter as much as the point forecast.
- Statistical versus ML forecasting must be decided honestly.
- Forecast accuracy targets and tracking need setting.

## Workflow

1. Decompose the series: trend, seasonality, holidays, and events — what structure exists before any model.
2. Start with the naive baselines: last value, seasonal-naive, and moving average; every model must beat them or retire.
3. Choose the model by structure and data volume: exponential smoothing and ARIMA-class for single series, gradient boosting for many related series with covariates.
4. Validate with rolling-origin backtests: train to time T, forecast T+1..T+h, roll forward; never shuffle — time series validation respects time.
5. Measure with scale-aware metrics: MAPE for communication, MASE against the seasonal-naive baseline for honesty.
6. Produce prediction intervals, not just points: planning needs the range; a point forecast pretends certainty that does not exist.
7. Check interval calibration: the 95 percent interval should contain roughly 95 percent of outcomes — measure it.
8. Handle the drivers: known future events (launches, holidays) enter as covariates; unknowns enter as interval width.
9. Track forecast versus actual in production; accuracy decays and models retrain on a schedule, not on vibes.
10. Communicate honestly: the forecast is a range with assumptions; presenting the point alone is malpractice.

## Inputs

- The historical series with as much history as exists.
- Known future events and covariates.
- The planning horizon and decision cadence.
- Accuracy expectations from the business.

## Outputs

- A decomposition of the series structure.
- Baseline comparisons (naive and seasonal-naive) for every model.
- Rolling-origin validation results with scale-aware metrics.
- Calibrated prediction intervals with production tracking.

## Key Rules

- No model ships without beating the naive baselines on rolling-origin backtests.
- Validation rolls forward in time; shuffled validation on time series is self-deception.
- MASE against seasonal-naive is the honesty metric; MAPE alone flatters every model.
- Forecasts carry calibrated intervals; a point-only forecast hides the risk the business is actually taking.
- Interval calibration is measured, not assumed.
- Known future events are covariates; pretending the calendar is a mystery inflates error.
- Forecast accuracy is tracked in production; decay triggers retraining on a schedule.
- Simple beats complex until complexity earns its maintenance; an un-debuggable forecaster is a liability.

## Examples

```python
"""Forecast validation: rolling-origin backtests and interval calibration.

RollingOrigin splits time forward only; Mase scores against the
seasonal-naive baseline; IntervalCalibration checks that the 95
percent interval behaves like one.
"""

import statistics


def SeasonalNaive(train: list, horizon: int, season: int = 7) -> list:
    # The baseline every real model must beat.
    return [train[-season + (h % season)] for h in range(horizon)]


def RollingOrigin(series: list, horizon: int, initialTrain: int, model) -> list:
    # Train to T, forecast T+1..T+h, roll forward. Time never shuffles.
    folds = []
    for cut in range(initialTrain, len(series) - horizon + 1, horizon):
        train = series[:cut]
        actual = series[cut:cut + horizon]
        predicted = model(train, horizon)
        folds.append({"train_size": cut, "actual": actual, "predicted": predicted})
    return folds


def Mase(actual: list, predicted: list, train: list, season: int = 7) -> float:
    # Scale-aware: 1.0 means no better than seasonal-naive.
    errors = [abs(a - p) for a, p in zip(actual, predicted)]
    naiveErrors = [abs(train[i] - train[i - season]) for i in range(season, len(train))]
    denominator = statistics.mean(naiveErrors) if (naiveErrors) else 1.0
    return round(statistics.mean(errors) / max(denominator, 1e-9), 3)


def Mape(actual: list, predicted: list) -> float:
    # Communication metric; misleading near zero.
    errors = [abs(a - p) / max(abs(a), 1e-9) for a, p in zip(actual, predicted)]
    return round(100 * statistics.mean(errors), 2)


def IntervalCalibration(outcomes: list) -> dict:
    # outcomes: [{"actual": float, "lower": float, "upper": float}]
    # A 95% interval should contain about 95% of actuals.
    if (not outcomes):
        return {"coverage": None}
    contained = sum(1 for o in outcomes if (o["lower"] <= o["actual"] <= o["upper"]))
    coverage = contained / len(outcomes)
    return {"n": len(outcomes), "coverage": round(coverage, 3),
            "target": 0.95, "calibrated": abs(coverage - 0.95) <= 0.05}


def ForecastReport(point: float, lower: float, upper: float, assumptions: list) -> str:
    # The forecast is a range with assumptions, stated together.
    range_ = f"[{lower:.0f}, {upper:.0f}]"
    assumptionText = "; ".join(assumptions)
    return f"Forecast {point:.0f}, 95% interval {range_}. Assumes: {assumptionText}."
```
