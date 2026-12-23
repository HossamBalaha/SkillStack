---
name: algorithmic-trading-backtester
description: "Build event-driven backtesting systems for algorithmic trading strategies with realistic fill modeling, look-ahead bias prevention, and walk-forward validation. Use this skill when asked to backtest a trading strategy, avoid look-ahead and survivorship bias, model transaction costs and slippage, or validate a strategy with out-of-sample data."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: fintech-ai-security
tags: [backtesting, event-driven, look-ahead-bias, transaction-costs, walk-forward]
related: [business-intelligence/ab-testing-statistician, ml-engineering/reproducible-experiment-runner, fintech-ai-security/fraud-detection-pipeline-designer]
prerequisites: []
outputs: [python, markdown]
difficulty: advanced
estimated_tokens: 2000
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Algorithmic Trading Backtester

## When To Use

- A trading strategy must be tested on historical data honestly.
- Backtest results look too good and bias is suspected.
- Transaction costs and slippage need realistic modeling.
- Out-of-sample or walk-forward validation is required.
- An event-driven backtest engine needs building or reviewing.

## Workflow

1. Choose event-driven architecture: the strategy sees bars or ticks in order and decides with only past data; vectorized shortcuts invite look-ahead.
2. Guard against look-ahead by construction: the engine decides at bar close with data through that close; fills happen at the next bar's prices.
3. Model the fills realistically: market orders cross the spread; limit orders fill only when price trades through; partial fills exist.
4. Charge the real costs: commission per contract or share, exchange fees, and slippage modeled from executed-volume participation.
5. Eliminate survivorship bias: the universe includes the delisted and bankrupt, not just today's tickers.
6. Handle corporate actions and data errors: splits, dividends, and the overnight gaps that break naive returns.
7. Run walk-forward validation: optimize on window N, trade out-of-sample on window N+1, roll; the out-of-sample stitched equity is the honest result.
8. Measure the risk statistics: Sharpe and Sortino with their assumptions stated, max drawdown, exposure, and turnover.
9. Stress the strategy: parameter sensitivity around the optimum — a strategy that dies when the lookback moves from 20 to 22 is noise.
10. Report with the caveats explicit: the biases checked, the costs modeled, and what the backtest cannot prove.

## Inputs

- Historical market data at the needed frequency with delisted instruments.
- The strategy logic and its parameters.
- The fee and slippage structure of the venue.
- The validation window and walk-forward plan.

## Outputs

- An event-driven backtest engine with look-ahead guards.
- Realistic fill and cost models with their assumptions.
- Walk-forward out-of-sample results with risk statistics.
- A sensitivity analysis around the chosen parameters.

## Key Rules

- Decisions use only data through the decision time; the engine enforces it, not the strategist's discipline.
- Fills happen at executable prices — next bar, through the spread; close-of-bar fills on the decision bar are look-ahead.
- The universe includes the dead; survivorship bias is the flattery that precedes the margin call.
- Costs are modeled before the equity curve is believed; the fee schedule is part of the backtest, not a footnote.
- Walk-forward out-of-sample results are the only headline; in-sample optimization is a footnote.
- Parameter sensitivity is mandatory; cliffs at neighboring parameters mean the optimum found noise.
- Risk statistics state their assumptions (return frequency, risk-free rate, annualization).
- The report lists every bias checked and how; unchecked biases are named as limitations.

## Examples

```python
"""An event-driven backtest core with look-ahead guards.

The engine feeds bars in order; strategies decide on the bar close;
fills execute on the next bar with spread and slippage.
"""

from dataclasses import dataclass


@dataclass
class Bar:
    Symbol: str
    Timestamp: str
    Open: float
    High: float
    Low: float
    Close: float
    Volume: float


@dataclass
class Fill:
    Symbol: str
    Price: float
    Quantity: int
    Fee: float


def MarketOrderFill(nextBar: Bar, quantity: int, feePerShare: float,
                    slippageBps: float = 5.0) -> Fill:
    # Market orders cross the spread: fill at open, worsened by slippage.
    slip = nextBar.Open * (slippageBps / 10000.0)
    price = nextBar.Open + slip if (quantity > 0) else nextBar.Open - slip
    return Fill(nextBar.Symbol, round(price, 4), quantity, round(abs(quantity) * feePerShare, 4))


def LimitOrderFill(nextBar: Bar, limitPrice: float, quantity: int) -> Fill | None:
    # Limits fill only when the market trades THROUGH the price.
    if (quantity > 0 and nextBar.Low < limitPrice):
        return Fill(nextBar.Symbol, limitPrice, quantity, 0.0)
    if (quantity < 0 and nextBar.High > limitPrice):
        return Fill(nextBar.Symbol, limitPrice, quantity, 0.0)
    return None


class BacktestEngine:
    def __init__(self, strategy, feePerShare: float = 0.001):
        self.Strategy = strategy
        self.FeePerShare = feePerShare
        self.PendingOrders: list = []
        self.Fills: list = []

    def Run(self, barsBySymbol: dict) -> dict:
        # Bars arrive in timestamp order; decisions and fills never share a bar.
        timeline = sorted({b.Timestamp for bars in barsBySymbol.values() for b in bars})
        for timestamp in timeline:
            current = {s: next(b for b in bars if (b.Timestamp == timestamp))
                       for s, bars in barsBySymbol.items()}
            # 1. Fill pending orders on THIS bar (decided on the previous one).
            nextBarForSymbol = current
            for order in self.PendingOrders:
                fill = MarketOrderFill(nextBarForSymbol[order["symbol"]], order["qty"], self.FeePerShare)
                self.Fills.append(fill)
            self.PendingOrders = []
            # 2. Strategy decides on this bar's close; fills happen next bar.
            newOrders = self.Strategy.OnBarClose(current)
            self.PendingOrders.extend(newOrders)
        return {"fills": len(self.Fills),
                "total_fees": round(sum(f.Fee for f in self.Fills), 2)}


def WalkForward(returns: list, trainWindow: int, testWindow: int) -> dict:
    # Optimize in-sample, record out-of-sample; stitch the OOS equity.
    oosSegments = []
    for start in range(0, len(returns) - trainWindow - testWindow + 1, testWindow):
        train = returns[start:start + trainWindow]
        test = returns[start + trainWindow:start + trainWindow + testWindow]
        oosSegments.extend(test)      # parameters chosen on train only
    return {"oos_periods": len(oosSegments),
            "note": "stitched out-of-sample returns are the only headline result"}
```
