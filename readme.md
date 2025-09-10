
Awesome goal. Here’s a clear path to build it—and I dropped a production-style Python starter (full pipeline: data → features → labels → model → signals → backtest) in the canvas for you. You can run it locally and plug in your own data.

What you’ll build (two variants)
Intraday model (5-min bars) for XAUUSD, US30, US100.

Weekly swing model (daily bars) using longer horizons and more weight on fundamentals (COT, earnings, macro).

Core ingredients
Data you need

Prices: OHLC(V) for XAUUSD, US30, US100 (or futures proxies GC/YM/NQ for volume fidelity).

Macro calendar: CPI, NFP, FOMC, PMI, etc. (time, importance; create before/after-event flags).

COT: weekly commercials net positions (gold + index futures).

Earnings (Dow 30 & Nasdaq 100): date, component, weight, EPS surprise → aggregate to an index-weighted daily surprise.

Optional: DXY, 10Y yields, VIX as regime features.

Features (already wired in the starter)

Technicals: RSI(14), ATR(14), ADX(14), VWAP (intraday).

Market structure: swing highs/lows.

Candles: pin bars, engulfing (bull/bear).

Macro flags: 15-min pre, event bar, 15-min post (+ impact).

COT: commercials net and 52-week z-score (regime).

Earnings aggregate: index-weighted daily surprise (for US30/US100; zeroed for XAUUSD).

Labels & objectives

Uses a triple-barrier scheme:

ATR-based take-profit/stop.

Intraday horizon ≈ 12×5-min bars (≈1h) by default.

Swing horizon ≈ 5 daily bars.

Train a probability model (LightGBM/XGBoost fallback) to predict P(up) next horizon.

Signal logic (editable)

Long if P(up)>0.55, ADX>20, price>VWAP, and not on an event bar.

Short if P(up)<0.45, ADX>20, price<VWAP, not on event bar.

Flat in the 15-min window before/after high-impact releases.

Risk & exits

Position sizing by equity with ATR-based stops/targets (defaults: 1.5×ATR stop, 2.5×ATR target).

Transaction cost + slippage modeled in bps.

Add a day loss limit and max concurrent positions per symbol when you go live.

How to use the starter (quick)
Save your CSVs:

./data/prices/XAUUSD_5min.csv, US30_5min.csv, US100_5min.csv

(cols: datetime, open, high, low, close, [volume])

(Optional) Add:

./data/news/macro_calendar.csv (UTC timestamps, importance)

./data/cot/XAUUSD_cot.csv, US30_cot.csv, US100_cot.csv

./data/earnings/index_earnings.csv (date, ticker, weight, surprise)

Run the script (see canvas). It trains, generates signals, and prints an equity curve summary per symbol.

Deploying to a broker
Signal-only on TradingView (Pine Script) and execute manually or via webhook → MT5/CT/IBKR.

Direct execution via APIs: MetaTrader 5 Python, Interactive Brokers (ib_insync), OANDA/FXCM/Alpaca for CFDs/CFD-like indices.

Start with paper trading + walk-forward evaluation; never rely on in-sample equity curves.

Smart upgrades (after the baseline works)
Separate models per symbol & timeframe (intraday vs swing). Do NOT multi-task until you’ve validated per-asset edges.

Add ETF/futures breadth features (e.g., QQQ, DIA, VIX, rates, DXY).

Replace simple backtester with vectorbt / backtesting.py or a custom, event-driven backtest that honors stops intrabar.

News sentiment: lightweight headline polarity around high-impact events and earnings windows.

Position sizing: volatility targeting (e.g., 10% annualized per symbol), cap at X trades/day.

If you want, say the word and I’ll tailor the starter to your preferred data vendor and broker (e.g., MT5 Expert Advisor, IBKR, or TradingView + webhook)